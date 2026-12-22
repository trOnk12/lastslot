"""Exercise the booking contract against a disposable PostgreSQL instance."""
from pathlib import Path
import os
import secrets
import shutil
import socket
import subprocess as sp
import tempfile
import time
import unittest


IMAGE = "postgres:16-alpine"
ALEX = "SELECT * FROM reserve('Alex', 'a1', 'tue-1800');"
SAM = "SELECT * FROM reserve('Sam', 'a1', 'tue-1800');"
# Sam deliberately uses the same key as Alex here to test actor isolation.
TAKEN = "409|SLOT_TAKEN|"
REUSED = "422|KEY_REUSED|"


def run(*args, stdin=None):
    p = sp.run(args, input=stdin, text=True, capture_output=True, timeout=20)
    if p.returncode:
        raise RuntimeError(p.stderr or p.stdout or str(args))
    return p.stdout.strip()


def wait_for(predicate, description):
    deadline = time.monotonic() + 15
    while time.monotonic() < deadline:
        if predicate():
            return
        time.sleep(0.1)
    raise TimeoutError(description)


class BookingTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        if os.environ.get("LASTSLOT_PG") == "local":
            cls.start_local()
        else:
            cls.start_container()
        cls.psql.extend(["-XqAt", "-v", "ON_ERROR_STOP=1"])
        run(*cls.psql, stdin=Path(__file__).with_name("reserve.sql").read_text())

    @classmethod
    def start_local(cls):
        # Use a fresh cluster on loopback with a temporary password.
        temp = tempfile.TemporaryDirectory(prefix="lastslot-")
        cls.addClassCleanup(temp.cleanup)
        root = Path(temp.name).resolve()
        data = str(root / "data")
        with socket.socket() as sock:
            sock.bind(("127.0.0.1", 0))
            port = str(sock.getsockname()[1])
        secret = secrets.token_hex(24)
        password = root / "password"
        password.write_text(secret + "\n")
        run("initdb", "-D", data, "-U", "postgres", "--no-locale", "-E", "UTF8",
            "--auth=scram-sha-256", "--pwfile", str(password))
        password.write_text(f"127.0.0.1:{port}:postgres:postgres:{secret}\n")
        password.chmod(0o600)
        with (root / "data" / "postgresql.conf").open("a") as conf:
            conf.write(f"\nlisten_addresses = '127.0.0.1'\nport = {port}\nunix_socket_directories = ''\n")
        log = root / "postgres.log"
        try:
            run("pg_ctl", "-D", data, "-l", str(log), "-w", "start")
        except RuntimeError as err:
            if log.exists():
                raise RuntimeError(log.read_text()) from err
            raise
        cls.addClassCleanup(run, "pg_ctl", "-D", data, "-m", "fast", "-w", "stop")
        # Ignore any PG* settings inherited from a development shell.
        cls.psql = ["env", "-i", f"PATH={os.environ['PATH']}",
                    f"PGPASSFILE={password}", "psql", "-w", "-h", "127.0.0.1",
                    "-p", port, "-U", "postgres", "-d", "postgres"]
        actual = run(*cls.psql, "-XAt", "-c", "SHOW data_directory")
        if Path(actual).resolve() != Path(data):
            raise RuntimeError("Refusing to run outside the disposable cluster")

    @classmethod
    def start_container(cls):
        cid = run("docker", "run", "--rm", "-d", "--pull=never", "--network=none",
                  "-e", "POSTGRES_HOST_AUTH_METHOD=trust", IMAGE,
                  "-c", "listen_addresses=")
        cls.addClassCleanup(run, "docker", "rm", "-f", cid)
        # The image briefly starts another server during initialization.
        ready = 'test "$(cat /proc/1/comm)" = postgres && pg_isready -q -U postgres'
        wait_for(lambda: sp.run(["docker", "exec", cid, "sh", "-c", ready],
                                timeout=5).returncode == 0, "PostgreSQL startup")
        cls.psql = ["docker", "exec", "-i", cid, "psql", "-U", "postgres"]

    def sql(self, query):
        return run(*self.psql, stdin=query)

    def setUp(self):
        self.sql("TRUNCATE booking_requests, bookings RESTART IDENTITY;")

    def race(self, first, second):
        # Hold the table until both client sessions are actively waiting.
        # This forces overlap even when Docker starts one client much later.
        clients = []

        def start(statement):
            p = sp.Popen(self.psql, stdin=sp.PIPE, stdout=sp.PIPE,
                         stderr=sp.STDOUT, text=True)
            clients.append(p)
            p.stdin.write(statement + "\n")
            p.stdin.flush()
            return p

        try:
            gate = start("BEGIN; LOCK TABLE bookings IN ACCESS EXCLUSIVE MODE;")
            wait_for(lambda: self.sql("""
                SELECT count(*) FROM pg_locks WHERE relation = 'bookings'::regclass
                AND mode = 'AccessExclusiveLock' AND granted
            """) == "1", "gate did not acquire the table lock")
            workers = [start("SET application_name = 'racer'; " + q)
                       for q in (first, second)]
            wait_for(lambda: self.sql("""
                SELECT count(*) FROM pg_stat_activity
                WHERE application_name = 'racer' AND wait_event_type = 'Lock'
            """) == "2", "both clients must block before releasing the gate")
            gate.communicate("COMMIT;\n", timeout=10)
            self.assertEqual(gate.returncode, 0)
            replies = []
            for worker in workers:
                output, _ = worker.communicate(timeout=10)
                self.assertEqual(worker.returncode, 0, output)
                replies.append(output.strip())
            return replies
        finally:
            for p in clients:
                if p.poll() is None:
                    p.kill()
                    p.communicate()

    def test_lost_reply(self):
        self.sql(ALEX)  # Discard the response after the database commits.
        booking_id = self.sql("SELECT id FROM bookings WHERE actor = 'Alex'")
        self.assertTrue(booking_id.isdigit())
        self.assertEqual(self.sql(ALEX), "201|CONFIRMED|" + booking_id)
        self.assertEqual(self.sql("SELECT count(*) FROM bookings"), "1")

    def test_rollback_before_commit(self):
        self.sql("BEGIN; " + ALEX + " ROLLBACK;")
        self.assertEqual(self.sql("SELECT count(*) FROM bookings"), "0")
        self.assertEqual(self.sql("SELECT count(*) FROM booking_requests"), "0")
        self.assertTrue(self.sql(SAM).startswith("201|CONFIRMED|"))
        self.assertEqual(self.sql(ALEX), TAKEN)

    def test_new_key_after_lost_reply(self):
        self.sql(ALEX)
        retry = ALEX.replace("a1", "a2")
        self.assertEqual(self.sql(retry), TAKEN)
        self.assertEqual(self.sql(retry), TAKEN)
        self.assertEqual(self.sql(retry.replace("tue", "wed")), REUSED)
        self.assertEqual(self.sql("SELECT count(*) FROM booking_requests"), "2")
        self.assertEqual(self.sql("SELECT count(*) FROM bookings"), "1")

    def test_changed_slot(self):
        original = self.sql(ALEX)
        self.assertEqual(self.sql(ALEX.replace("tue", "wed")), REUSED)
        self.assertEqual(self.sql(ALEX), original)

    def test_two_actors_same_key(self):
        replies = self.race(ALEX, SAM)
        winner = self.sql("SELECT actor FROM bookings")
        self.assertIn(winner, ("Alex", "Sam"))
        confirmed = "201|CONFIRMED|" + self.sql("SELECT id FROM bookings")
        expected = [confirmed, TAKEN] if winner == "Alex" else [TAKEN, confirmed]
        self.assertEqual(replies, expected)
        self.assertEqual([self.sql(ALEX), self.sql(SAM)], expected)

    def test_concurrent_retries(self):
        a, b = self.race(ALEX, ALEX)
        self.assertEqual(a, b)
        self.assertRegex(a, r"^201\|CONFIRMED\|[1-9]\d*$")
        self.assertEqual(self.sql("SELECT count(*) FROM booking_requests"), "1")
        self.assertEqual(self.sql("SELECT count(*) FROM bookings"), "1")


if __name__ == "__main__":
    if os.environ.get("LASTSLOT_PG") != "local" and not shutil.which("docker"):
        raise SystemExit("Install Docker and run 'docker pull " + IMAGE + "' first.")
    unittest.main(verbosity=2)
