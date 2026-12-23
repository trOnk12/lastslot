# LastSlot database experiment

Optional worked example · [One conditional write](https://pachulski.dev/course/system-design/03-conditional-write) · [Read Committed](https://www.postgresql.org/docs/17/transaction-iso.html) · [Build your own service](../docs/weeks/01-backend.md#week-02)

Two people want Tuesday at 18:00. If Alex's phone loses the reply after the booking commits, which ID will Alex see when the phone retries?

## Run the six tests

From the project root, use Python 3.10+ and choose either Docker or local PostgreSQL. With a running Docker engine, download the official Linux image once.

```sh
docker pull postgres:16-alpine
python3 database/check.py
```

The Docker test command runs offline. It creates one disposable container, uses its own `psql` over a Unix socket and removes the container after the suite. There are no published ports or host mounts. Local trust authentication is for this isolated container only. No Python packages or host PostgreSQL installation are required.

With a local PostgreSQL installation on Linux or macOS, put `initdb`, `pg_ctl` and `psql` from the same version on PATH. Use a regular non-root user.

```sh
LASTSLOT_PG=local python3 database/check.py
```

Local mode creates a temporary cluster on a random loopback port with a generated password. It stops the cluster and deletes the temporary directory after the suite. Both modes use a new cluster. The tests truncate their own two tables between cases.

The two race tests hold an exclusive lock on the bookings table, start two independent database clients and wait until PostgreSQL reports both waiting on locks. Only then does the test release the gate. Both actors deliberately use key `a1` in the competing-actors test. The browser demo uses two different keys. The winner can vary. The tests check the results against the row that actually won.

## Contract

The future Spring service would execute one parameterized call at PostgreSQL's default `READ COMMITTED` isolation and commit before replying. Derive the actor from the authenticated identity. The phone must persist its key before the first send and reuse it across retries.

```sql
SELECT * FROM reserve('Alex', 'a1', 'tue-1800');
```

| Command | http_status | result_code | booking_id |
| --- | --- | --- | --- |
| First command for the free slot | 201 | CONFIRMED | Generated ID |
| Same actor, key and slot, even concurrently | 201 | CONFIRMED | Same ID |
| Different actor or fresh key after the slot was taken | 409 | SLOT_TAKEN | NULL |
| Replay of a rejected command | 409 | SLOT_TAKEN | NULL |
| Same actor and key with a changed slot after either outcome | 422 | KEY_REUSED | NULL |

The primary key on `booking_requests` serializes duplicate commands. The unique slot on `bookings` arbitrates different commands. A committed request without a confirmation ID records a final rejection. A crash before commit rolls back both writes. Replays compare the submitted slot with the stored one before considering the saved outcome.

## Limits

This is a SQL experiment with one fixed slot and a single booking operation. A new command with any other slot fails a database check. The Wednesday fixture only tests changed payloads on existing keys. The lost-reply test discards a committed result in the client. It does not simulate a network failure. The experiment has no HTTP service, authentication, cancellation, key expiry or notifications. The records are append-only after commit. Any future cancellation model must retain the original command outcome separately from the current availability of a slot.
