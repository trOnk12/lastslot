# 09–12 · Two clients, one booking history

[Roadmap](../../ROADMAP.md) · [Previous block](02-android.md) · [Next block](04-delivery.md)

Start with a working Android feature, the Kotlin reducer and the dated slot catalogue. Choose **Android + JVM desktop** for a cross-platform route without a Mac. Choose **Android + SwiftUI** for a native iOS route with a Mac and Xcode. A desktop build supplies no evidence about Kotlin/Native or Swift interoperability.

## Week 09

### Which rules can move out of Android?

**Predict.** If the only way to retry a lesson imports WorkManager, what exactly can a second client reuse?

**First hour this week** · [K01](../interview/kotlin.md#k01) · Move the same request log through both KMP targets. Change one retry key and show which common test catches the change. Explain what each platform must still own. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 041** · List Android imports at the feature boundary. Decide what can move and record one rejected abstraction.
- [ ] **Day 042** · Create the KMP module and first two targets. Make their test tasks discover a deliberately failing common test.
- [ ] **Day 043** · Move the booking transitions. Preserve the old client behaviour with regression tests.
- [ ] **Day 044** · Port the three original scenarios. Inject a clock and transport. Replace one key to prove both test runs notice.
- [ ] **Day 045** · Run a clean build for both targets. Report tools, task names, test counts and what is still platform-specific.

**Start here.** Answer the three questions in [design a shared-library boundary](https://pachulski.dev/course/kmp/chapter-design-and-verify-a-shared-library-boundary). Use [source-set dependencies](https://pachulski.dev/course/kmp/19-dependencies-per-source-set) and [expect/actual or an interface](https://pachulski.dev/course/kmp/22-expect-actual-or-an-interface) to decide where the clock, transport and local store belong.

**Build.** Follow [the existing-app migration](https://kotlinlang.org/docs/multiplatform/multiplatform-integrate-in-existing-app.html) for the first shared module. Keep Room and WorkManager adapters on Android for this exercise. Move pure transitions into `commonMain` and port your week 01 JVM checks into `commonTest` with [Kotlin’s multiplatform test tutorial](https://kotlinlang.org/docs/multiplatform/multiplatform-run-tests.html). Read [Android host-test configuration](https://developer.android.com/kotlin/multiplatform/plugin). Configure and run both chosen targets.

**Pass when** a clean checkout runs the same three scenarios on the chosen targets. List exact tasks, runtime and test counts for each. Mutate the retry key. Both reports should show the regression. A JVM-only CLI check in a directory called `commonMain` is just the baseline.

**Agent review.** Ask the agent to argue for platform-specific code in one place. Reject or accept that boundary based on the code needed by both clients.

**Further work.** Move networking behind [a multiplatform Ktor client](https://ktor.io/docs/client-create-multiplatform-application.html). Use [MockEngine](https://ktor.io/docs/client-testing.html) to feed 201, 409, 422 and transport failure. Keep the actual HTTP loss test from week 03.

## Week 10

### Can a disposed screen receive a stale confirmation?

**Predict.** Alex leaves the booking screen while the client waits. A result arrives. Which state must still be updated, and which observer should be gone?

**First hour this week** · [A2](../interview/android.md#a2) · Repeat the two-window lifetime problem with the second client. Disconnect a collector, then check whether the screen is released and the pending work can still finish. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 046** · Build an empty second client. Show one real catalogue response before writing the booking feature.
- [ ] **Day 047** · Connect shared state. Expose one booking action using a typed adapter and account-scoped identity.
- [ ] **Day 048** · Race the same and different commands from both clients. Reconcile results using independent server reads.
- [ ] **Day 049** · Leave a screen mid-request. Measure collector teardown and verify durable state still resolves.
- [ ] **Day 050** · Demonstrate the two clients. Document one platform difference you verified without relying on generated code.

**Start here.** Trace [effect identity and cancellation](https://pachulski.dev/course/compose/chapter-trace-identity-effects-and-accessible-output). Decide which work belongs to the screen and which belongs to the persistent booking.

**Build.** Put a one-screen second client around the week 09 module. Use a typed transport and [map HTTP responses](https://ktor.io/docs/client-response-validation.html). Reuse the shared Ktor adapter if you built it, otherwise put a small adapter in the client.

- **Desktop.** Use [the Compose Multiplatform project tutorial](https://kotlinlang.org/docs/multiplatform/compose-multiplatform-new-project.html) for the JVM target. Read [lifecycle events](https://kotlinlang.org/docs/multiplatform/compose-lifecycle.html) and [desktop ViewModel setup](https://kotlinlang.org/docs/multiplatform/compose-viewmodel.html) before attaching collectors.
- **iOS.** Follow the SwiftUI integration part of [the Kotlin networking tutorial](https://kotlinlang.org/docs/multiplatform/multiplatform-ktor-sqldelight.html). Check [how Swift sees a Kotlin Flow](https://pachulski.dev/learning/swift-loses-the-type-of-a-kotlin-flow) and [what suspension means on iOS](https://pachulski.dev/course/ios/00-frozen-not-stopped). Implement explicit subscription cleanup.

**Pass when** two actors with distinct commands race for a single occurrence and see 201 and 409. As a control, retry one actor’s identical command on both clients and observe the same ID twice. Navigate away before delivery. The old view stays disposed and the receipt remains available when the owner returns.

**Agent review.** Ask the agent to identify the exact line releasing the observer. Prove it with a listener count or a lifecycle test.

## Week 11

### How can a successful receipt describe a cancelled lesson?

**Predict.** Alex books, cancels and loses the cancellation reply. Sam books that time. Alex retries the original creation. Can a 201 be correct while the current state says cancelled?

**First hour this week** · [K02](../interview/kotlin.md#k02) · A replayed receipt reports success for a lesson that has since been cancelled. Predict the history and current state separately, then challenge your projection with a late callback. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 051** · Describe historical receipts and current status separately. Write a cancellation contract and stale-version test.
- [ ] **Day 052** · Migrate a copy of week 08 data. Ensure the old client can still interpret its supported responses.
- [ ] **Day 053** · Implement cancellation and rebooking. Race two cancellation requests with one expected version.
- [ ] **Day 054** · Replay Alex’s creation after Sam books. Check that the old receipt cannot reactivate a cancelled lesson.
- [ ] **Day 055** · Demonstrate freshness after a delayed response. Specify how a future sync token would recover missing changes.

**Start here.** Compare [replay and a stale edit](https://pachulski.dev/course/backend-ops/17-edit-conflict) with [read-after-write freshness](https://pachulski.dev/course/system-design/06-freshness). Inspect how your week 02 schema prevents a second owner. An unconditional `UNIQUE(slot)` would prevent reuse even after cancellation.

**Build.** Add a status and version. Keep command outcomes immutable and current booking state separate. Migrate to [a unique partial index](https://www.postgresql.org/docs/17/indexes-partial.html) for active bookings. Adapt [the conflict target and predicate](https://www.postgresql.org/docs/17/sql-insert.html). Give cancellation its own command identity and an expected version. Make the UI reconcile the historical receipt with a current authorised read.

**Pass when** Alex cancels, Sam books the same occurrence and Alex’s original key still yields the original creation receipt. There is one active booking, Sam’s. Alex’s current view stays cancelled. A replay of an old conflict remains a conflict after the slot opens. Include a migration test with existing records.

**Agent review.** Ask the agent to build a table with separate columns for historical outcome, current status and slot owner. Compare each value with an independent SQL query.

**Further work.** Adapt [incremental sync and token invalidation](https://developers.google.com/workspace/calendar/api/guides/sync) to a change feed with deletion markers. Advance the saved token after the last page. A token reset rebuilds the cache but leaves pending work intact. [Sequence values](https://www.postgresql.org/docs/17/functions-sequence.html) alone cannot establish commit order. Test one slow writer committing after a later ID.

## Week 12

### Can two moves destroy a confirmed lesson?

**Predict.** Alex has slot A, Sam has B and both want C. A client cancels A before trying to reserve C. What happens when Sam gets there first?

**First hour this week** · [K08](../interview/kotlin.md#k08) · Give both clients two local times with the same label. Decide how to identify the exact occurrence and verify what a losing move preserves after rollback. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 056** · Write a concurrent rescheduling test. Run a deliberately incomplete move in isolation to document the loss risk.
- [ ] **Day 057** · Build an atomic move with ordered locks. Test stale versions, failed moves and repeated commands.
- [ ] **Day 058** · Race two moves into C. Inject rollback after the first write. Verify both original bookings are recoverable.
- [ ] **Day 059** · Test both Warsaw clock transitions with explicit offsets. Render the same instant on both clients.
- [ ] **Day 060** · Run assessment 3 against the older isolated fixture. Record any compatibility break and a migration decision.

**Start here.** Revisit [the two-write failure](https://pachulski.dev/course/backend-ops/07-commit). Use [transaction rollback](https://www.postgresql.org/docs/17/tutorial-transactions.html) and [row locks and deadlocks](https://www.postgresql.org/docs/17/explicit-locking.html) to sketch one indivisible move.

**Build.** Retain the week 08 APK and its isolated test environment for an upgrade drill. Give the move a distinct intent key, expected version and exact target occurrence. In one transaction lock the affected catalogue rows in a consistent order, recheck ownership, version and availability, then move. Replay an already resolved move before applying a fresh version check. Store instants and render them with a named zone. Use [valid offsets in ZoneRules](https://developer.android.com/reference/java/time/zone/ZoneRules) and [Kotlin time conversion examples](https://kotlinlang.org/api/kotlinx-datetime/kotlinx-datetime/kotlinx.datetime/to-instant.html).

**Pass when** the winner owns C and the loser keeps their original slot. An injected rollback leaves both source bookings unchanged. Test Warsaw on 29 March 2026 at 02:30, which has no valid offset, and 25 October 2026 at 02:30, which has two. Reject the gap and require an explicit choice in the overlap. Test both resulting instants.

**Agent review.** Give an agent a schedule with reversed lock order. Ask it to predict who waits for whom. Verify with two database sessions and bounded waits.

[Continue to identity and delivery](04-delivery.md)
