# LastSlot · 120 days of engineering

**Start in [the from-scratch branch](https://github.com/trOnk12/lastslot/tree/from-scratch).** There is no application code there. Your job is to build a booking system that can explain what happened when a customer never received an answer.

This is a full-time practice plan for an experienced mobile developer learning backend ownership. It assumes Kotlin, Git and familiarity with Android. It teaches the backend from a first transaction. Each week has five working days. Each block ends with an independently reproducible assessment. **24 weeks × 5 days × 8 hours = 960 planned hours.** Log actual work and outcomes separately.

[First day](https://github.com/trOnk12/lastslot/issues/1) · [Assessments](docs/assessments.md) · [Working with an AI reviewer](docs/ai-workflow.md) · [Review findings](docs/review.md)

## Interview option

Use the [seven-week Google interview track](docs/interview/README.md) for the first hour of days 001–035. Start with [K01](docs/interview/kotlin.md#k01). The 35 sessions replace the fundamentals exercises below during those weeks, including Friday's first hour. Keep the engineering assignments, review time and release assessments. Return to the usual first hour on day 036. If practising for a later coding round, use days 036 and 037 for the [two reserved mocks](docs/interview/mocks.md#later-round) and resume on day 038.

## Before the first session

- **On a phone** open the [brief](https://github.com/trOnk12/lastslot/tree/from-scratch) and write two histories of the same missing reply. Try it without hints. The first exercise is reasoning. The programming work needs a development environment.
- **Week 01** use [Git](https://git-scm.com/book/en/v2/Git-Basics-Getting-a-Git-Repository), [JDK 21](https://adoptium.net/installation/) and [the Kotlin CLI](https://kotlinlang.org/docs/command-line.html) or [Gradle with Kotlin](https://kotlinlang.org/docs/gradle-configure-project.html). Write the first tests and implementation yourself. Use [feature branches and pull requests](https://docs.github.com/en/get-started/using-github/github-flow) against your own integration branch.
- **Week 02** add [PostgreSQL](https://www.postgresql.org/docs/17/tutorial-install.html) and [Docker](https://docs.docker.com/get-docker/) for container integration tests. A disposable local database is useful for SQL practice. Record any unrun container scenarios.
- **Week 04** install [Android Studio](https://developer.android.com/studio/install). Prepare an emulator or device. A Mac and Xcode are needed only for the iOS path. Desktop is the alternate second target.
- **Week 17** choose your own evaluator language. [Python](https://www.python.org/downloads/) is sufficient. The deterministic exercises require no paid model, production account or cloud spend.

## A working day

| Time | Assignment |
| --- | --- |
| 1 h | Work independently. Predict the result, practise one fundamental and write a falsifiable acceptance check. |
| 3 h | Write the smallest implementation and its tests. Keep ownership of the key decision. |
| 2 h | Integrate it. Change timing, inject a fault or reproduce a stale-client bug. Capture an observable result. |
| 1 h | Review the diff yourself, then ask a peer or agent for a counterexample. Verify the review. |
| 1 h | Fix the highest-impact finding, document a trade-off or use this as a buffer. Finish with one reproducible command or device procedure. |

Take breaks outside these working blocks. Keep two days each week free. Treat the hours as capacity. Spend extra time on the failing behaviour before adding another feature. The five daily tasks inside each week are checkboxes you can copy into your own issue. A checked box means you can show the evidence.

## Choose a week

Open a week for its daily assignments, worked reading, implementation references, failure case, acceptance checks and AI review exercise. Each **Start here** section begins with a relevant lesson on pachulski.dev. Predict the answer before opening it. Consult the other linked guides when you reach that part of the task.

| Week | Days | What must work by Friday |
| --- | --- | --- |
| [01](docs/weeks/01-backend.md#week-01) | 001–005 | Write your own Kotlin model. Switch users with a booking still pending. |
| [02](docs/weeks/01-backend.md#week-02) | 006–010 | Race real Spring Boot requests against one PostgreSQL database. |
| [03](docs/weeks/01-backend.md#week-03) | 011–015 | Recover from a lost reply. Prove what changes after rollback. |
| [04](docs/weeks/01-backend.md#week-04) | 016–020 | Connect the first Compose client to dated slots. **Assessment 1** |
| [05](docs/weeks/02-android.md#week-05) | 021–025 | Survive actual process death with a persisted Room queue. |
| [06](docs/weeks/02-android.md#week-06) | 026–030 | Coordinate manual retry, WorkManager, cancellation and abandoned work. |
| [07](docs/weeks/02-android.md#week-07) | 031–035 | Ship the history endpoint and a paged cache that survives a stale refresh. |
| [08](docs/weeks/02-android.md#week-08) | 036–040 | Show TalkBack recovery and test UI behaviour. **Assessment 2** |
| [09](docs/weeks/03-kmp.md#week-09) | 041–045 | Move shared code to KMP. Verify tests on two targets. |
| [10](docs/weeks/03-kmp.md#week-10) | 046–050 | Race two actual clients and detach an observer mid-request. |
| [11](docs/weeks/03-kmp.md#week-11) | 051–055 | Cancel and rebook without stale receipts reviving a lesson. |
| [12](docs/weeks/03-kmp.md#week-12) | 056–060 | Reschedule atomically across competing requests and clock changes. **Assessment 3** |
| [13](docs/weeks/04-delivery.md#week-13) | 061–065 | Implement login, workspace isolation and safe replay after account changes. |
| [14](docs/weeks/04-delivery.md#week-14) | 066–070 | Recover a worker that died after a provider accepted a notification. |
| [15](docs/weeks/04-delivery.md#week-15) | 071–075 | Rebuild a Java consumer’s projection from retained events. |
| [16](docs/weeks/04-delivery.md#week-16) | 076–080 | Exercise CI, migration and binary rollback. **Assessment 4** |
| [17](docs/weeks/05-ai.md#week-17) | 081–085 | Create a bilingual evaluation with a genuinely separate test set. |
| [18](docs/weeks/05-ai.md#week-18) | 086–090 | Measure the model against rules and preserve manual fallback. |
| [19](docs/weeks/05-ai.md#week-19) | 091–095 | Bind human approval to an exact, current offer. |
| [20](docs/weeks/05-ai.md#week-20) | 096–100 | Diagnose an incident through a read-only MCP tool. **Assessment 5** |
| [21](docs/weeks/06-operations.md#week-21) | 101–105 | Follow a booking through traces, metrics and an alert. |
| [22](docs/weeks/06-operations.md#week-22) | 106–110 | Measure capacity without counting fast failures as successes. |
| [23](docs/weeks/06-operations.md#week-23) | 111–115 | Restore an isolated backup and measure what was lost. |
| [24](docs/weeks/06-operations.md#week-24) | 116–120 | Observe a user, fix a problem and hand off a release. **Assessment 6** |

## Keep the first hour difficult

Practise the current problem on paper, then implement a tiny version without AI. State time and space costs. On Fridays defend a design decision without notes. Use [MIT 6.006 lecture notes](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/pages/lecture-notes/) and [Kotlin collection behaviour](https://kotlinlang.org/docs/collections-overview.html) as recurring references.

| Block | Independent challenge |
| --- | --- |
| 1 | Compare a linear scan with a map keyed by actor and intent. Demonstrate why [concurrent increments](https://pachulski.dev/course/jvm/04-shared-counter) can still lose work. |
| 2 | Design a queue for the next due retry. Explain when [a priority queue](https://pachulski.dev/course/jvm/chapter-choose-a-data-structure-for-pending-work) helps and what it cannot persist. |
| 3 | Merge two sorted booking histories with ties. State how [cursor ordering](https://pachulski.dev/course/system-design/05-history) changes your algorithm. |
| 4 | Detect missing event versions using a set and an ordered buffer. Bound memory when [a gap never closes](https://pachulski.dev/course/system-design/chapter-rebuild-a-concert-seating-map-from-reservation-events). |
| 5 | Write a table-driven scorer and [property tests](https://pachulski.dev/course/testing/02-property-based-testing). Permuting case order must preserve the outcome. |
| 6 | Use [a query plan](https://www.postgresql.org/docs/17/using-explain.html) and [window functions](https://www.postgresql.org/docs/17/tutorial-window.html) to explain the slowest requests. Compare wait time with service time. |

## If the schedule slips

Keep the core walkthrough, its negative control and the review. Defer items marked **Further work** first. When a prerequisite is missing, use a small fixture and explicitly leave integration open. Repeat a failed assessment before calling the release complete. Billing limits, missing hardware or a missing reviewer belong in the evidence log.

## Months 7–12

Use monthly release cycles only if there is a real problem to address. For each cycle write [one user story](https://www.gov.uk/service-manual/agile-delivery/writing-user-stories), validate it, deliver a small change, observe it and issue [release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository). Choose from real feedback, [a postmortem](https://sre.google/workbook/postmortem-culture/), an accessibility regression, an old-client incompatibility, a [webhook reconciliation problem](https://docs.stripe.com/webhooks) or a [recovery rehearsal](https://pachulski.dev/course/system-design/13-recovery). Record actual maintenance dates, who used it with permission, and what you learned. Keep independent project work, user pilots and paid engagements distinct.
