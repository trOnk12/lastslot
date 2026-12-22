# LastSlot in 24 weeks

**Can you tell a learner whether Tuesday’s lesson is theirs after the phone dies?** Start with [the three-click lab](lab/index.html). Over six four-week blocks, replace its assumptions with code that can fail in the same ways a real booking system can.

This is a build plan. [The verification log](docs/verification.md) lists the evidence available so far. Budget roughly **6–10 hours per week**. Some weeks may take longer, especially native iOS work and deployment. Stretch a block if needed. Keep the demo runnable at the end of each session.

[1 · Backend](#1-backend) · [2 · Android](#2-android) · [3 · KMP](#3-kmp) · [4 · Delivery](#4-delivery) · [5 · AI](#5-ai) · [6 · Operations](#6-operations)

## How to follow along

1. **Predict.** Draw the phone, API and database. Mark the exact point where the connection fails. Write down what each knows.
2. **Build.** Choose one row below. Work on one observable behaviour in a branch. Add a failing test or measure the baseline first.
3. **Use an agent.** Give it the problem, constraints and acceptance test. Ask for a counterexample before a patch. Review the diff, run the checks and keep one example of a decision you made. See [the AI workflow](docs/ai-workflow.md).
4. **Explain.** Close the editor. Take two minutes to explain the trade-off in your own words. Record a 60–90 second demo or add a short result to the PR. Include the commit and a command someone else can run.

If you have only an hour, reproduce a failure and leave a failing test on your branch. If AI finishes the patch quickly, change the order of events, inject another failure or ask a peer to challenge the design. Move on when you can predict and explain the result.

## 1. Backend

**Goal** — One real request from a client to PostgreSQL, with a repeatable demonstration of the difference between a lost reply and a failed transaction.

| Week | Build | Evidence to keep |
| --- | --- | --- |
| 01 | [Break a retry and guard account changes](https://github.com/trOnk12/lastslot/issues/1). Run the existing SQL, Kotlin and assistant checks. Switch accounts with work still pending. | A failing test, a small fix and a trace that shows Sam cannot send Alex’s saved command. |
| 02 | [Put Spring Boot in front of PostgreSQL](https://github.com/trOnk12/lastslot/issues/2). Use Kotlin, JDBC, Flyway, a Gradle wrapper, OpenAPI and Testcontainers. Keep test users local. | Race 20 different commands, then 20 copies of one. Compare HTTP results, distinct IDs and committed rows. |
| 03 | [Drop the reply after commit](https://github.com/trOnk12/lastslot/issues/3). Add a test transport that can close the connection. Compare with rollback before commit. | A short video with the same timeout and two different outcomes. Include a test that would fail if the server issued a fresh booking on replay. |
| 04 | Add a bookable slot catalogue, one accessible Compose screen and a thin client. Use a central time zone for this first schedule. Keep the local demo reproducible with one command. | Someone can launch the demo, race the phone with a second client and see the winner. Publish request examples and a versioned API contract. |

**Review question** — Why does a unique index stop a second winner without telling Alex which request won? Explain what happens when two service replicas handle the same key.

**Read while building** — [PostgreSQL isolation](https://www.postgresql.org/docs/current/transaction-iso.html) and [Spring Boot with Testcontainers](https://docs.spring.io/spring-boot/reference/testing/testcontainers.html).

## 2. Android

**Goal** — Recover from real process death with a UI that communicates uncertainty clearly.

| Week | Build | Evidence to keep |
| --- | --- | --- |
| 05 | Use Room to persist the command before network I/O. Restore it through a ViewModel and StateFlow. Keep credentials outside the queued payload. | Kill the app before send and after commit. Reopen it and inspect the same key. Verify a failed local write prevents transmission. |
| 06 | Give WorkManager and manual retry the same queue. Make ownership atomic. Bound transient retries with backoff and jitter. Handle cancellation, throttling and expired sessions separately. | Reconnect while tapping retry. Show one final result. Test that 409 and 422 stop retries and cancellation propagates. |
| 07 | Add booking history with stable cursor pagination. Refresh the first page while a second booking arrives. Exercise Room transactions and Paging 3 with RemoteMediator. | Tests for duplicate timestamps, a stale page and a refresh after process death. Explain the secondary sort key. |
| 08 | Test Compose semantics, TalkBack focus, large text, switch access and recovery announcements. Measure startup or list performance on a named device. | A device recording showing uncertainty, conflict and success without relying on colour. Keep manual accessibility findings separate from automated results. |

**Review question** — What survives rotation, process death, logout and a reinstall? Identify which component has authority to recover each state.

**Read while building** — [Offline-first Android](https://developer.android.com/topic/architecture/data-layer/offline-first), [Compose tests](https://developer.android.com/develop/ui/compose/testing) and [accessibility checks](https://developer.android.com/guide/topics/ui/accessibility/testing).

## 3. KMP

**Goal** — Two clients use the same booking rules and recover from stale state. Choose Android plus iOS when a Mac and Xcode are available. Otherwise start with a JVM desktop tutor console and keep iOS validation explicitly open.

| Week | Build | Evidence to keep |
| --- | --- | --- |
| 09 | Move the reducer into a Gradle KMP module. Move rules into common tests. Build a Ktor client with typed responses and injected clock and storage interfaces. | Run common tests on two targets. List which APIs still belong to Android and why. |
| 10 | Build the tutor console or a small SwiftUI client. Expose predictable state and lifecycle cancellation at its platform boundary. | Start the same action on both clients. Show the winning ID, a conflict on the other client and no stale view updates after navigation. |
| 11 | Give bookings a version. Model cancellation and release of availability separately from original receipts. Add a change cursor and deletion records. | Replay a previously successful booking after cancellation. The receipt is historical. The current schedule stays cancelled until a new booking wins. |
| 12 | Add rescheduling as a single transaction. Order locks consistently. Handle ambiguous local times and concurrent changes. | Race two moves into one open slot. The loser keeps their old lesson. Test both a skipped and a repeated hour in Europe/Warsaw. |

**Review question** — Which parts can be shared safely when a platform pauses the app halfway through a network operation? Explain where the data model ends and presentation begins.

**Read while building** — [Sharing Kotlin code across platforms](https://kotlinlang.org/docs/multiplatform/multiplatform-share-on-platforms.html).

## 4. Delivery

**Goal** — Give users control of their data and keep notification failures from changing booking outcomes.

| Week | Build | Evidence to keep |
| --- | --- | --- |
| 13 | Replace local identities with an established OIDC provider and native authorization code flow with PKCE. Bind every command and receipt to an authenticated user and tutor workspace. | A role matrix and tests for another user’s receipt, expired access, logout mid-retry and a wrong workspace. Check logs for personal data and tokens. |
| 14 | Store an outbox event with the booking. Add a worker and a fake notification provider. Use stable event IDs and test provider deduplication. | Crash after the provider accepts a send and before the worker records success. Show why a provider without deduplication can still send twice. |
| 15 | Add a Java consumer of the event contract. Handle redelivery, poison events and out-of-order arrivals. Start with a local queue. Try Kafka only if independent replay would help. | Rebuild a read model from an event log. Compare it with the authoritative state after duplicates, missing events and restarts. |
| 16 | Add a local identity provider profile, a repeatable migration path and an automated pipeline for builds, tests and a deployable container. Include rollback instructions. | Install an older version, upgrade with existing bookings, then run the previous app against the expanded schema. Keep the checks and release notes. |

**Review question** — If the booking commits and notification delivery stops for a day, what can customers see? Describe the recovery procedure and the limits of your delivery guarantee.

**Read while building** — [OAuth for native apps](https://www.rfc-editor.org/rfc/rfc8252.html).

## 5. AI

**Goal** — Decide with evidence whether an assistant improves scheduling. AI-assisted implementation and review have been part of every week. This block tests AI inside the product.

| Week | Build | Evidence to keep |
| --- | --- | --- |
| 17 | Grow the [bilingual evaluation](assistant/README.md) to at least 60 synthetic cases. Write rules for corrections, ambiguity, time zones and cancellations. Freeze a separate unseen set before prompt changes. | Show accuracy by category, avoidable questions, wrong proposals and invalid outputs. Compare against an improved parser and always asking. |
| 18 | Add one replaceable model adapter behind a feature flag. Use a typed proposal, a timeout, a spend limit and a manual fallback. Keep a deterministic fake for CI. | Record the model and prompt versions, repeats, latency, cost and errors on the holdout. Show what happens during an outage. |
| 19 | Give an agent a read-only availability tool with a narrow scope. Test stale snapshots and untrusted text. Bind user approval to the exact proposed slot, account and expiry. | Change the requested time after approval, then consume the original slot elsewhere. Neither path may silently book a substitute. |
| 20 | Build a local, read-only MCP tool for synthetic failure traces. Ask a coding agent to turn a trace into a regression test. Keep its credentials separate from the booking service. | Publish a trace, a diagnosis, the test and your review. Check that the generated test actually fails against a known bad revision. |

**Review question** — What should stay deterministic even if the model reaches 100% on your examples? Identify a measurable threshold at which you would disable the model.

## 6. Operations

**Goal** — Operate the service long enough to make decisions based on observed failures and user feedback.

| Week | Build | Evidence to keep |
| --- | --- | --- |
| 21 | Link mobile attempts, HTTP spans, database work and worker delivery. Use OpenTelemetry and a small dashboard for unknown outcomes, recovery time and oldest pending event. | Trace one lost reply through recovery using synthetic IDs. Show which correlations are safe to log. Write a one-page runbook. |
| 22 | Load test one popular time and a spread of ordinary bookings. Check query plans, pool saturation, lock waits and p95 latency. Repeat after changing one variable. | Publish the workload, environment, raw counts and before/after numbers. Record correctness under load alongside speed. |
| 23 | Deploy a small staging environment with reproducible infrastructure. Use a local environment if cost is a concern. Restore an encrypted backup into an isolated copy. Rehearse a bad rollout. | Record actual recovery time, the last recoverable booking and a rollback drill. Label local and cloud results precisely. |
| 24 | Invite a tutor to try synthetic bookings. Observe one task without coaching. Fix the biggest friction point. Review data retention and access before using any real data. | A release, anonymised feedback with permission, one measured improvement, a short architecture walkthrough and an honest list of limitations. |

**Review question** — Which alarm would detect that people are seeing “unknown” for ten minutes while every server dashboard is green?

**Read while building** — [OpenTelemetry traces](https://opentelemetry.io/docs/concepts/signals/traces/).

## Once the first release works

Keep an operating log through months 7–12 if people are using the project. Each month, choose the next problem from usage, incidents or a real request. Keep dated evidence of work, including quiet maintenance such as upgrading a dependency, practising recovery, fixing an accessibility regression or reviewing a contribution.

Choose one extension based on evidence. A tutor who repeatedly fills cancellations might benefit from a fair waitlist. A second booking channel may justify a webhook and reconciliation job. Several teams trying to reproduce the same bug might justify extracting the retry lab as a reusable test tool.

A useful release note names the behaviour that changed, how to reproduce it, the trade-off and a link to the test. Mark drills as drills and keep unmeasured outcomes open.
