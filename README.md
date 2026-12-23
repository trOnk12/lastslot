# LastSlot

**You tap Book. The connection drops. Is the lesson yours?**

A tutor has one lesson left on Tuesday at 18:00. Alex receives no answer after tapping Book. Sam wants the same time. Build the client, database and service that can tell each person what happened. Later, give a scheduling assistant permission to suggest a time while the user retains control of the booking.

## Start with an empty project

**[Open the from-scratch branch](https://github.com/trOnk12/lastslot/tree/from-scratch)** · [Day 1](https://github.com/trOnk12/lastslot/issues/1) · [120-day plan](ROADMAP.md) · [Six assessments](docs/assessments.md)

The **from-scratch** branch contains the problem statement, mentoring instructions and a Git ignore file. It starts before the worked examples were added. There are no classes, tests, schemas, Gradle projects or model answers. You write them.

**From your phone**, open [the first brief](https://github.com/trOnk12/lastslot/blob/from-scratch/README.md) and write two possible histories for that missing reply. Make a prediction before reading the first lesson.

**At your keyboard**, [clone just the starting branch](https://git-scm.com/docs/git-clone) and [create an integration branch](https://git-scm.com/docs/git-switch).

```sh
git clone --single-branch --branch from-scratch https://github.com/trOnk12/lastslot.git
cd lastslot
git switch -c my-build
```

Keep your work on `my-build` in a repository you can write to. Use [feature branches](https://docs.github.com/en/get-started/using-github/github-flow) and target your integration branch when [opening pull requests](https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/creating-a-pull-request). The course and optional experiments live on `main`. You can read the lessons online without merging those files into your implementation.

## One project, including Google interview practice

**[Follow the daily checklist from week 1](docs/weeks/01-backend.md#week-01).** Each day pairs a problem you can tackle from memory with the change you will make in LastSlot. On day 001, find a conflicting retry in [four booking attempts](docs/interview/kotlin.md#k01). Turn the same history into your first failing test. Later, replay it against PostgreSQL, restore the pending request on Android and run the test on both KMP targets.

The [interview guide](docs/interview/README.md) explains the timing, review and scoring. The weekly checklist is the schedule. Practise speaking in English and coding without help first, then use [AI review](docs/ai-workflow.md) on your own work. Keep mock answers, scores and employer stories private. An interview algorithm belongs in the application only if the product actually needs it.

## What you will build

The roadmap budgets five eight-hour days a week for 24 weeks. Every week includes a concrete problem, a prediction, targeted readings, five daily assignments, acceptance checks and an AI review exercise. Each block ends with a release rehearsal. Use the [coaching prompts](docs/ai-workflow.md) to practise AI-assisted engineering without handing over the coding.

| Weeks | What to demonstrate |
| --- | --- |
| [01–04 · Kotlin and Spring Boot](docs/weeks/01-backend.md) | Race two API processes against PostgreSQL. Lose the reply after a commit. Show the difference after rollback. |
| [05–08 · Android](docs/weeks/02-android.md) | Recover after process death. Make the outcome understandable with TalkBack. |
| [09–12 · Kotlin Multiplatform](docs/weeks/03-kmp.md) | Coordinate two clients. Reschedule a lesson without losing a confirmed time. |
| [13–16 · Identity and delivery](docs/weeks/04-delivery.md) | Protect old receipts, recover a crashed worker and roll back an application release. |
| [17–20 · AI](docs/weeks/05-ai.md) | Measure bilingual scheduling suggestions and diagnose a failure with read-only tools. |
| [21–24 · Operations](docs/weeks/06-operations.md) | Trace slow bookings, recover a backup and hand the service to a reviewer. |

These are planned builds. The [course review](docs/review.md) explains the design decisions and remaining limits.

## Optional reference lab

This branch also preserves four small AI-assisted experiments. They run independently. A learner can skip all four. Compare them only after making an independent attempt.

<details>
<summary>Open the worked examples and their limitations</summary>

| Experiment | Prerequisite | Scope |
| --- | --- | --- |
| [Browser simulation](lab/index.html) | Browser | Compare two retry choices. No live model or backend. |
| [Kotlin reducer](shared/README.md) | Kotlin CLI and JDK | Injected responses and reconstructed state. No Android app. |
| [Database race](database/README.md) | Python 3.10+ and PostgreSQL or Docker | Two concurrent sessions against one fixed occurrence. |
| [AI scoring exercise](assistant/README.md) | Python 3.10+ | Historical development examples with known limitations. |

For the browser lab [download the main ZIP](https://github.com/trOnk12/lastslot/archive/refs/heads/main.zip) separately, extract it and open `lab/index.html`. Compare both outcomes. The [design note](docs/design.md) and [verification record](docs/verification.md) describe what the experiments show. A passing lab is separate from completing the course.

</details>

Use only synthetic examples in public issues, recordings and pull requests.
