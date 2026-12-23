# 01–04 · Was the lesson booked?

[Roadmap](../../ROADMAP.md) · [Clean start](https://github.com/trOnk12/lastslot/tree/from-scratch) · [Next block](02-android.md)

Start in [the empty workspace](https://github.com/trOnk12/lastslot/tree/from-scratch). Write your own model, tests and database schema. The tools can generate an empty project. You own the behaviour. Compare with [the optional experiment](../../README.md#optional-reference-lab) only after your own first attempt. Keep all identities and data synthetic.

## Week 01

### Can Sam send Alex’s saved request?

**Predict.** Alex saves a command with actor `Alex`, key `a1` and slot `tue-1800` and loses the reply. Sam signs in on the same phone. The saved request records its original owner. What else must the phone know before it can send safely?

**Five working days** · [First hour and review](../interview/README.md#how-to-use-one-hour)

Open the linked exercise before reading its references. After the timer, use the result in the change on the same line. Keep personal answers and mock scores private.

- [ ] **Day 001** · [K01 · Retry identity](../interview/kotlin.md#k01) — First write two histories for the missing reply. Create your Kotlin project. Use Alex’s attempts in a test that fails if timeout means rejection or success. Implement the first behaviour. Keep the changed-slot case for day 008.
- [ ] **Day 002** · [A1 · State lifetime](../interview/android.md#a1) — Predict what the future phone must restore. Recover the same intent twice in plain Kotlin and save the prediction for day 021.
- [ ] **Day 003** · [K02 · Delivery log](../interview/kotlin.md#k02) — Feed repeated deliveries and a stale callback through the restored client. Keep one log of distinct actor/key pairs and one of identical retries for the database race.
- [ ] **Day 004** · [L1 · Influence](../interview/leadership.md#l1) — Explain why the account change matters to someone outside engineering. Switch Alex → signed out → Sam → Alex and change accounts during dispatch. Check the fake transport for an unauthorised send.
- [ ] **Day 005** · [T1 · Timed mock](../interview/mocks.md#t1) — After the timer, challenge one assumption in the retry test. Break the key in a temporary copy, show red and green and review the diff yourself before AI.

**Start here.** Work through [the lost booking reply](https://pachulski.dev/course/system-design/04-retry-identity) and [whose bookmark may be read](https://pachulski.dev/course/backend-ops/09-owner). Draw a line between command identity and the signed-in session. Learn [how to mutate a test](https://pachulski.dev/course/testing/01-mutation-testing) before deliberately changing a key.

**Build.** Follow [issue 1](https://github.com/trOnk12/lastslot/issues/1). Create your own Kotlin project with the [Kotlin CLI](https://kotlinlang.org/docs/command-line.html) or [a Kotlin Gradle project](https://kotlinlang.org/docs/gradle-configure-project.html) and [wrapper](https://docs.gradle.org/current/userguide/gradle_wrapper.html). Write a failing test for a lost reply. Implement the smallest model that can submit, wait, recover and resolve one booking. Add checks for a process restart and a stale callback. In a scratch copy deliberately change the key on retry, confirm your test fails, then revert only the mutation. Write a failing account-switch test around a fake dispatcher. Pass an immutable account-bound session to the transport. If that session changes during refresh, check again before dispatch. Preserve the original unresolved command.

**Pass when** a missing session and Sam’s session each yield zero sends. Alex signing back in sends the original key and slot. A late reply can update only Alex’s stored state. Switching users between eligibility and dispatch never sends Alex’s request as Sam. Save the red and green test output. The current repo has no real credential adapter.

**Agent review.** Ask for two timings that could invalidate your guard. Choose one the agent did not test and explain how a real adapter would enforce it.

## Week 02

### Can the database pick a winner across independent requests?

**Predict.** Twenty clients send one key each. Then repeat on a clean database with twenty copies of one command. Predict the number of HTTP successes, distinct booking IDs and stored request rows before running.

**Five working days** · [First hour and review](../interview/README.md#how-to-use-one-hour)

Open the linked exercise before reading its references. After the timer, use the result in the change on the same line. Keep personal answers and mock scores private.

- [ ] **Day 006** · [K03 · Request counts](../interview/kotlin.md#k03) — Define which client calls count at a time boundary. Keep this rule in the race harness. Write the API contract and expose one local test route.
- [ ] **Day 007** · [A2 · Resource lifetime](../interview/android.md#a2) — Draw what can outlive a screen and what survives a server restart. Design the schema and prove commit and rollback through independent connections.
- [ ] **Day 008** · [K04 · Concurrent calls](../interview/kotlin.md#k04) — Prepare the client timing check for tomorrow’s race using one clock. Add JDBC, a migration and both test identities. Check success, replay and rejection. Compare day 001’s changed slot on a recorded key (422) with an unknown slot on a new key (400).
- [ ] **Day 009** · [L2 · Disagreement](../interview/leadership.md#l2) — Test two competing designs on paper, then run both races through two processes sharing PostgreSQL. Compare day 003’s distinct and repeated inputs, measure overlap and verify the winner independently.
- [ ] **Day 010** · [B1 · Timed mock](../interview/mocks.md#b1) — Afterwards, explain one contract decision with independent SQL counts. Run success, replay, conflict, changed payload, rollback and concurrent replay. Save a clean-checkout command.

**Start here.** Trace [one booking through Spring MVC](https://pachulski.dev/course/backend-ops/chapter-follow-one-booking-through-spring-mvc-and-a-database-transaction), then [the conditional write](https://pachulski.dev/course/system-design/03-conditional-write). Create your own tables with [PostgreSQL’s SQL tutorial](https://www.postgresql.org/docs/17/tutorial-sql.html). Test lost reply, fresh key, changed payload, rollback, competing actors and concurrent identical requests in a disposable database. Read PostgreSQL’s [Read Committed section](https://www.postgresql.org/docs/17/transaction-iso.html) to predict what each statement sees after a conflict wait.

**Build.** [Create a Kotlin Spring project](https://kotlinlang.org/docs/jvm-create-project-with-spring-boot.html) with a [pinned Gradle wrapper](https://docs.gradle.org/current/userguide/gradle_wrapper.html). Adapt [the JDBC walkthrough](https://kotlinlang.org/docs/jvm-spring-boot-add-db-support.html) to PostgreSQL. Use [one migration mechanism](https://docs.spring.io/spring-boot/how-to/data-initialization.html) and [versioned Flyway files](https://documentation.red-gate.com/flyway/flyway-concepts/migrations/versioned-migrations). Design your own transaction. Have your service and test setup use one schema source. Record why each unique constraint exists. See [the constraints tutorial](https://www.postgresql.org/docs/17/ddl-constraints.html) and [the conflict clause](https://www.postgresql.org/docs/17/sql-insert.html). Once a migration has shipped, add another migration for each change.

1. For a first sitting implement `POST /bookings`. Require `Idempotency-Key` and a slot ID. Derive the actor from [a server-side test identity](https://docs.spring.io/spring-security/reference/servlet/test/mockmvc/authentication.html). For real-port tests use local-only test accounts, with no identity override in a release profile. Return `201` and the original ID, `409 SLOT_TAKEN` or `422 KEY_REUSED`. Use a bound SQL call inside [a Spring transaction](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/annotations.html). Commit a business rejection as a receipt. A thrown exception that rolls the transaction back would erase that rejection. Use [the JDBC reference](https://docs.spring.io/spring-framework/reference/data-access/jdbc/core.html) for parameter binding.
2. Follow the [Testcontainers REST lab](https://testcontainers.com/guides/testing-spring-boot-rest-api-using-testcontainers/) with a [real server port](https://docs.spring.io/spring-boot/reference/testing/spring-boot-applications.html). Start the clients together before they acquire connections. See [the start-gate example](https://developer.android.com/reference/java/util/concurrent/CountDownLatch). A barrier inside a smaller connection pool can stall the entire test.
3. Use [issue 2](https://github.com/trOnk12/lastslot/issues/2) for the full acceptance matrix. Reset the database between the following runs.

| Run | HTTP responses | Booking rows | Request rows |
| --- | --- | ---: | ---: |
| Two actors each use keys 01–10 for one slot | One 201 and nineteen 409s | 1 | 20 |
| One actor submits the same key and payload 20 times | Twenty 201s with one ID | 1 | 1 |

**Pass when** both rows hold and replaying the losing command still returns 409. Validate syntax and authorisation first. Compare a stored key’s payload before checking current availability. An existing key with a changed slot returns 422. A fresh key for an unknown slot returns 400 with no write. Those codes are project choices. Compare them with [HTTP response semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-15).

**Agent review.** Ask which test could stay green with an in-memory lock. Explain how to challenge it with two service processes sharing PostgreSQL.

## Week 03

### Can the same transport failure hide opposite outcomes?

**Predict.** In both runs Alex receives no HTTP response. Decide whether retrying can ever return a genuine conflict even with the correct key.

**Five working days** · [First hour and review](../interview/README.md#how-to-use-one-hour)

Open the linked exercise before reading its references. After the timer, use the result in the change on the same line. Keep personal answers and mock scores private.

- [ ] **Day 011** · [K05 · Transaction trace](../interview/kotlin.md#k05) — Mark the nested calls within a single synchronous path on both timelines. Identify the real transaction boundary and the independent observation needed to prove commit.
- [ ] **Day 012** · [A3 · Two senders](../interview/android.md#a3) — Predict what a hidden retry could conceal. Disable it for the experiment. Route Alex through the proxy and demonstrate a healthy control.
- [ ] **Day 013** · [K06 · Event order](../interview/kotlin.md#k06) — Arm reply suppression before sending. Prove commit in a separate database session. Merge the harness observations, restart from the saved intent and verify the same booking ID.
- [ ] **Day 014** · [L3 · Uncertainty](../interview/leadership.md#l3) — Explain what support can safely tell Alex. Arm the fault again before sending. Force rollback, verify no receipt, let Sam take the slot and prove Alex now loses.
- [ ] **Day 015** · [T2 · Timed mock](../interview/mocks.md#t2) — Afterwards, reproduce both histories twice from clean data. Record a 90-second comparison and name the evidence that changed your conclusion.

**Start here.** Compare [the write boundary](https://pachulski.dev/course/system-design/02-write-boundary) with [what a running-service test proves](https://pachulski.dev/course/backend-ops/02-test). First discard a successful SQL return in the test client. This week you cut the actual connection.

**Build.** Put [Toxiproxy in Testcontainers](https://java.testcontainers.org/modules/toxiproxy/) on Alex’s path only. For a service bound to a random host port follow [Testcontainers host networking](https://java.testcontainers.org/features/networking/). Register the bound port before launching the proxy. Prove a healthy request crosses the proxy first. Read the [downstream timeout fault](https://github.com/Shopify/toxiproxy) and [client timeout settings](https://ktor.io/docs/client-timeout.html). Suppress downstream bytes before sending. Disable automatic transport retries. Use a test-only [transaction completion callback](https://docs.spring.io/spring-framework/docs/current/javadoc-api/org/springframework/transaction/support/TransactionSynchronization.html) to coordinate inspection from a separate connection. In the control run, [force rollback](https://docs.spring.io/spring-framework/reference/data-access/transaction/declarative/rolling-back.html) before commit. Remove the fault for the retry. Run a separate connection-close variant after proving the commit. A closed socket and a read timeout are distinct transport errors. Both leave the client unsure.

| After the first attempt | Committed booking and receipt rows | Sam tries directly | Restarted Alex retries `a1` |
| --- | --- | --- | --- |
| Committed, reply missing | One of each | 409 | 201 with the original ID |
| Rolled back, reply missing | Zero of each | 201 | 409 |

**Pass when** [issue 3](https://github.com/trOnk12/lastslot/issues/3) has one trace per row and a 90-second walkthrough. Restart the test client from a saved command fixture. Check exactly one booking at the end of each run. No fault switch belongs in a public API.

**Agent review.** Give an agent only the client logs. Mark any claim it makes about the winner before the retry as unsupported.

## Week 04

### Which Tuesday did the user pick?

**Predict.** Two Tuesdays both show 18:00 in Warsaw. Why would the starter’s `tue-1800` key collapse them into one lesson?

**Five working days** · [First hour and review](../interview/README.md#how-to-use-one-hour)

Open the linked exercise before reading its references. After the timer, use the result in the change on the same line. Keep personal answers and mock scores private.

- [ ] **Day 016** · [K08 · Dated openings](../interview/kotlin.md#k08) — Turn a boundary example into a migration test. Compare two Tuesdays, two tutors and the same displayed local time using occurrence IDs.
- [ ] **Day 017** · [A5 · Accessible identity](../interview/android.md#a5) — Predict how someone distinguishes two similar labels. Expose the catalogue and versioned API examples, then race two valid slots on one key.
- [ ] **Day 018** · [K10 · Catalogue data](../interview/kotlin.md#k10) — Use two similar tutor handles in the fixture. Build the first Compose list. Reorder it and check selection still names the same occurrence.
- [ ] **Day 019** · [L4 · Owning a mistake](../interview/leadership.md#l4) — Decide which misleading message would block release. Connect Book and show unknown, success and conflict. Verify the database from a second client.
- [ ] **Day 020** · [B2 · Timed mock](../interview/mocks.md#b2) — Afterwards, defend one release decision with evidence from a clean assessment 1 run. Tag only a passing build.

**Start here.** Study [the old-client contract exercise](https://pachulski.dev/course/backend-ops/05-contract) and [PostgreSQL’s time-zone examples](https://www.postgresql.org/docs/17/datatype-datetime.html). Store an occurrence ID, tutor and workspace, start instant and named display zone. A timestamp with time zone alone cannot recover the original zone name.

**Build.** Migrate the fixed-slot constraint to a [catalogue with foreign keys and uniqueness](https://www.postgresql.org/docs/17/ddl-constraints.html). Seed two Tuesdays and a third slot for later moves. Add `GET /slots`. Describe [the key header](https://learn.openapis.org/specification/parameters.html) and [payloads and responses](https://learn.openapis.org/specification/content.html) in OpenAPI. Create [an empty Android project](https://developer.android.com/studio/projects/create-project). Use [the Compose network codelab](https://developer.android.com/codelabs/basic-android-kotlin-compose-getting-data-internet) for one list, a Book button and a visible result. Keep networking replaceable. Follow [emulator host addressing](https://developer.android.com/studio/run/emulator-networking-address), [debug-only certificate trust](https://developer.android.com/privacy-and-security/security-config) and [Compose semantics](https://developer.android.com/develop/ui/compose/accessibility/semantics). Keep the production trust policy unchanged.

**Pass when** both Tuesdays can be booked independently. Reuse one key for the second valid slot and get 422 without reserving it. Use a new key and succeed. Show unknown, confirmed and taken states on the screen. Document [one health-gated Compose command](https://docs.docker.com/compose/how-tos/startup-order/) for API and database plus separate app installation steps.

**Agent review.** Ask for a compatibility review of one old request and one new response. Keep an example of a change that would break a still-installed client.

**Further work.** Race different valid payloads on one actor and key. Expect one creation and one 422. Record which slot won and why a retry cannot switch it.

[Continue to Android](02-android.md)
