# LastSlot

**You tap Book. The phone times out. Is the lesson yours?**

A tutor has one lesson left on Tuesday at 18:00. Alex books it. The server commits the booking, but the reply never reaches the phone. Sam asks a scheduling assistant for the same time and approves the request. The server declines Sam's request. Alex opens the app again.

Both clients could say “slot taken” even though Alex has a booking. Try to explain why before reading the last row.

| Request | Server | What the client knows |
| --- | --- | --- |
| Alex sends key `a1` | Creates booking `b1`. Response lost. | Unknown |
| Sam sends key `s1` | Returns 409 | This request lost |
| Alex retries with a new key `a2` | Returns 409 | The original outcome is still unknown |
| Alex retries with the original key `a1` | Replays 201 and `b1` | Confirmed |

The unique slot prevents a second winner. The saved result tells the first winner what happened.

## Start here

[Download the project](https://github.com/trOnk12/lastslot/archive/refs/heads/main.zip), extract the ZIP and open [lab/index.html](lab/index.html) in a browser. Try **Use new key a2** first, then **Compare with a1**. The simulation runs locally without a server or API key.

- [Trace the phone's state transitions](shared/README.md) with the Kotlin command-line compiler and a JDK.
- [Race two real PostgreSQL sessions](database/README.md) using Docker and Python.
- [Compare a literal parser with a recorded AI trial](assistant/README.md) using 12 English and Polish scheduling messages. Python 3.10+ is enough.
- [Check the local results and limits](docs/verification.md), including a deliberately broken retry.

These are isolated experiments. The goal is to connect them through a Kotlin and Spring Boot service and a Kotlin Multiplatform client, then test what happens when parts fail.
