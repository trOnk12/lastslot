# LastSlot

**You tap Book. The phone times out. Is the lesson yours?**

A tutor has one lesson left on Tuesday at 18:00. Alex books it. The server saves the booking, but the reply never reaches the phone. Sam approves a request for the same lesson through a scheduling assistant. When Alex reconnects, both clients could show “slot taken”. One of them owns the booking.

[Try the lab](#try-the-lab) · [Follow the 24-week roadmap](ROADMAP.md) · [Take the first issue](https://github.com/trOnk12/lastslot/issues/1) · [See what passed](docs/verification.md)

## Try the lab

[Download the ZIP](https://github.com/trOnk12/lastslot/archive/refs/heads/main.zip), extract it and open **lab/index.html** in a browser. Or clone the repository.

```sh
git clone https://github.com/trOnk12/lastslot.git
cd lastslot
python3 -m http.server 8000 --bind 127.0.0.1 --directory lab
```

Open [localhost:8000](http://127.0.0.1:8000). Click **Book as Alex**, then **Approve Sam’s request**. Choose **Use new key a2**. Before clicking **Compare with a1**, predict which of these will change — the database row, the response, or the message on Alex’s phone.

<details>
<summary>Show the two endings</summary>

| Request | Server decision | What the client knows |
| --- | --- | --- |
| Alex sends key `a1` | Creates booking `b1`. Response lost. | Unknown |
| Sam sends key `s1` | Returns 409 | This request lost |
| Ending A · Alex retries with a new key `a2` | Returns 409 | The original outcome is still unknown |
| Ending B · Alex retries with the original key `a1` | Replays 201 and `b1` | Confirmed |

Both endings leave one booking in the database. A unique slot keeps two people from winning. A stored result lets the original winner recover their receipt. That second guarantee is why the phone needs to remember its key before it sends the first request.

</details>

[See the sequence diagram](docs/design.md) and the control case in which Sam wins, even though Alex sees exactly the same timeout.

## What works today

The four experiments run independently. The browser simulates both clients and the server. It makes no calls to an AI model or a database. The Kotlin and SQL checks exercise their own implementations of the same booking rules.

| Start with | What you can investigate | Requirements |
| --- | --- | --- |
| [Interactive lab](lab/index.html) | Compare both retries and inspect the request trace | A browser |
| [Kotlin state machine](shared/README.md) | Lose a reply, restore a pending intent, ignore a stale callback | Kotlin compiler and JDK |
| [PostgreSQL transactions](database/README.md) | Force two sessions to compete, replay a receipt and roll back a write | Python 3.10+ and Docker or local PostgreSQL |
| [Assistant evaluation](assistant/README.md) | Compare a literal parser and one recorded AI response on 12 Polish and English requests | Python 3.10+, no API key |

The [verification log](docs/verification.md) distinguishes local results, intentional failures and checks still to run. The Spring Boot service, connected Android app, second KMP target and live model integration are planned work.

## Build along

Start with [issue 1](https://github.com/trOnk12/lastslot/issues/1). Alex signs out while the request is queued. Sam signs in on the same phone. Can the worker send Alex’s booking under Sam’s account? This is a small Kotlin exercise you can do before installing Android Studio.

| Weeks | Deliverable | Question the demo answers |
| --- | --- | --- |
| 01–04 | [A Kotlin and Spring Boot API](https://github.com/trOnk12/lastslot/issues/2) with PostgreSQL | What happens when the connection dies after commit? |
| 05–08 | Android, Compose, Room and WorkManager | Can a TalkBack user recover after process death? |
| 09–12 | Kotlin Multiplatform and a second client | What if two devices reschedule into one opening? |
| 13–16 | Identity, events, a Java consumer and CI/CD | Can a worker crash without losing the booking or duplicating a notification? |
| 17–20 | Bilingual AI evaluation, human approval and read-only tools | Does the assistant improve scheduling and know when to ask? |
| 21–24 | Tracing, load tests, recovery drills and a pilot | Can a maintainer diagnose and recover an incident? |

The [weekly plan](ROADMAP.md) gives each week a deliverable, a failure to reproduce and evidence to keep. Follow it in your own branch, or open an [experiment](https://github.com/trOnk12/lastslot/issues/new?template=experiment.md) with a small reproducible case.

## Working with AI

Try [the coding-agent exercise](docs/ai-workflow.md). Ask an agent for a counterexample. Predict the result yourself. Break one assumption in a temporary copy and see whether the test notices. Include the evidence in your pull request.

The first version was developed with AI assistance. All examples use synthetic data. Please keep private messages, production logs, secrets and real learner details out of issues and pull requests.
