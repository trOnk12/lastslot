# 05–08 · Recover on a real phone

[Roadmap](../../ROADMAP.md) · [Previous block](01-backend.md) · [Next block](03-kmp.md)

Begin with the week 04 screen, one synthetic signed-in account and a test transport you can pause. A deterministic fake can teach the state transitions. Keep the end-to-end check open until you have used a running service and a fresh app process.

## Week 05

### What survives when Android removes the process?

**Predict.** Alex rotates the device, then backgrounds the app and Android kills the process. Make a three-column sketch for UI state, pending command and booking receipt. Which object can restore each column?

**Start here.** Compare [the ViewModel’s lifetime](https://pachulski.dev/course/android/21-the-viewmodel-outlives-the-screen) with [process death](https://pachulski.dev/course/android/22-when-the-process-is-gone), then try [the database as the source of truth](https://pachulski.dev/course/sysdesign/08-the-database-is-the-truth).

**Build.** Use the [Room persistence lab](https://developer.android.com/codelabs/basic-android-kotlin-compose-persisting-data-room) for entity and DAO design and [read, update and test](https://developer.android.com/codelabs/basic-android-kotlin-compose-update-data-room) for Flow and UI state. Persist an account-scoped intent, slot, key and attempt number before dispatching your network request. Drive the screen from database changes using a ViewModel and StateFlow. Read [Kotlin Flow](https://kotlinlang.org/docs/coroutines-flow.html) and [state production](https://developer.android.com/topic/architecture/ui-layer/state-production). Keep credentials outside the queue. Store the original booking receipt separately from current status. Word the UI accordingly so a later cancellation cannot turn a historical receipt into a false promise.

**Five working days**

- [ ] **Day 021** · Trace which values survive rotation, backgrounding and process death. Write the restart test plan first.
- [ ] **Day 022** · Implement an account-scoped Room queue. Simulate a failed write and prove zero network calls.
- [ ] **Day 023** · Build a reactive screen from the stored state. Test an observer detaching and reattaching.
- [ ] **Day 024** · Kill the background process before sending, after server commit and after response before local persistence.
- [ ] **Day 025** · Restart and reconcile all three cases. Save device, process IDs and observed receipts.

**Pass when** a failed local transaction sends zero requests. Pause before send, then separately after server commit. In each run background the app, use the [ADB activity manager](https://developer.android.com/tools/adb) command `adb shell am kill <package>`, confirm that the original process is gone and reopen the app. Capture the old and new process IDs. Recover the same key from disk. In the committed case, verify the original booking ID. A rotation or an in-memory Room test cannot establish this result.

**Agent review.** Give an agent a passing rotation test and ask which persistence claim is still unproven. Add the missing device procedure to the PR.

## Week 06

### What if the retry button and the worker wake up together?

**Predict.** WorkManager wakes just as Alex presses retry. What coordinates these two callers if only one goes through the scheduler?

**Start here.** Try [resume persistent work without repeating its effect](https://pachulski.dev/course/android/chapter-work-without-a-screen) and [make cancellation observable](https://pachulski.dev/course/android/chapter-threads-coroutines-and-flow). Compare the queue disciplines in [which retry runs next](https://pachulski.dev/course/jvm/chapter-choose-a-data-structure-for-pending-work).

**Build.** Follow the [WorkManager codelab](https://developer.android.com/codelabs/basic-android-kotlin-compose-workmanager). Route both callers through a conditional Room update. See [one winner under contention](https://pachulski.dev/course/system-design/03-conditional-write) and [Kotlin concurrency](https://kotlinlang.org/docs/shared-mutable-state-and-concurrency.html). Claim due work with an owner and an expiry. Only the claiming attempt may finish it. Recheck the account at dispatch. Choose one retry scheduler. Read [constraints and backoff](https://developer.android.com/develop/background-work/background-tasks/persistent/getting-started/define-work) and [transient fault handling](https://learn.microsoft.com/en-us/azure/architecture/best-practices/transient-faults) before choosing a cap, retry limit and jitter policy.

| Outcome | Local rule |
| --- | --- |
| 201 or replay | Store the receipt and finish. |
| 409 or 422 | Stop automatic retries. Explain the specific conflict. |
| Expired session or account mismatch | Pause without changing the owner. |
| Lost reply, 429 or transient 5xx | Keep the key. Respect applicable server retry guidance. Bound delays and attempts. Surface unresolved work when exhausted. |
| Coroutine cancellation | Propagate cancellation. Allow a new owner to recover an expired claim. |

**Five working days**

- [ ] **Day 026** · Choose a retry owner. Classify timeout, rejection, throttling, expired identity and cancellation.
- [ ] **Day 027** · Race two claimants with a fake clock. Test expiry, abandoned claims and a stale completion.
- [ ] **Day 028** · Integrate WorkManager. Make a manual retry compete with the background worker via the same queue.
- [ ] **Day 029** · Simulate offline recovery, an account switch and retry exhaustion. Verify the final state stays recoverable.
- [ ] **Day 030** · Review battery and request costs. Replay the incident with a delayed old callback and capture the outcome.

**Pass when** a [worker test](https://developer.android.com/develop/background-work/background-tasks/testing/persistent/worker-impl) with a [controlled coroutine scheduler](https://developer.android.com/kotlin/coroutines/test) makes one send while a lease is valid. Simulate a crash, let a second attempt claim the work, deliver the old callback last and show that the recovered receipt survives. Across a crash there can be two physical sends and only one booking.

**Agent review.** Ask the agent to remove one retry mechanism. Explain which layer now owns scheduling and why total attempts remain bounded.

## Week 07

### What if two bookings have the same timestamp?

**Predict.** Rows `(10:00, 13)` and `(10:00, 12)` straddle a page boundary. Page two asks for records strictly older than 10:00. Which one disappears?

**Start here.** Break the three strategies in [history pagination](https://pachulski.dev/course/system-design/05-history). Then read [the feed exercise on tied rows](https://pachulski.dev/course/sysdesign/chapter-design-a-feed-from-the-screen-to-storage).

**Build.** Start by defining `GET /bookings?after=…&limit=…`. A seeded fake is enough for the first test. Scope the data to the signed-in workspace and actor. Use immutable `(created_at, id)` descending as the complete position. See [the keyset examples](https://docs.gitlab.com/development/database/keyset_pagination/) and [query cost exercise](https://pachulski.dev/course/backend-ops/08-query). In [RemoteMediator’s page-key example](https://developer.android.com/topic/libraries/architecture/paging/v3-network-db), replace the example’s keys with the server cursor. Store rows and cursor atomically per account. A refresh advances a generation. Ignore results from earlier generations.

**Five working days**

- [ ] **Day 031** · Seed history with tied timestamps and two accounts. Define the cursor contract before touching the UI.
- [ ] **Day 032** · Implement and index the history query. Compare results with a complete sorted snapshot at page sizes 1 and 20.
- [ ] **Day 033** · Add a RemoteMediator and atomic cursor writes. Show the first page after an offline restart.
- [ ] **Day 034** · Stall append, refresh after a new insert, then complete the stale append. Prove pending bookings survive.
- [ ] **Day 035** · Switch users and refresh again. Archive the query plan, paging tests and a short offline recording.

**Pass when** [Paging tests](https://developer.android.com/topic/libraries/architecture/paging/test) split tied timestamps across pages without gaps or duplicates. Delay append, insert a newer booking, refresh, then finish the old append. The newest page and cursor survive. Restart the app and verify that switching accounts and clearing history cannot lose a queued command. Repeat against the real endpoint before claiming integration.

**Agent review.** Ask for an input that passes with a page size of 20 and fails at size 1. Check it by hand. Compare [a multicolumn index](https://www.postgresql.org/docs/17/indexes-multicolumn.html) with the sort order in your query.

## Week 08

### Does the user know which booking succeeded?

**Predict.** The icon turns green. A screen reader user is still focused on Retry. What information did the user actually receive?

**Start here.** Try [the TalkBack selection example](https://pachulski.dev/learning/android-talkback-selection) and compare [two visually identical buttons](https://pachulski.dev/measured/005-compose-accessibility/). Predict the accessible name, state and available action before inspecting the tree.

**Build.** Apply [the Compose accessibility codelab](https://developer.android.com/codelabs/jetpack-compose-accessibility) and [state descriptions and live regions](https://developer.android.com/develop/ui/compose/accessibility/semantics) to uncertainty, confirmation and conflict. Use [Compose tests](https://developer.android.com/develop/ui/compose/testing) to inspect the semantics tree. Follow [manual TalkBack and Switch Access testing](https://developer.android.com/guide/topics/ui/accessibility/testing) for traversal and announcement timing. Test large text and keyboard focus too.

**Five working days**

- [ ] **Day 036** · Review the UI with the screen hidden. Predict the spoken state for each booking outcome.
- [ ] **Day 037** · Add semantic assertions and correct labels, roles and dynamic announcements. Test the retry action.
- [ ] **Day 038** · Perform manual TalkBack, switch, keyboard and large-text checks. Document every issue before fixing it.
- [ ] **Day 039** · Fix the most serious issue and rerun. Measure one user journey on a specified device as time permits.
- [ ] **Day 040** · Run assessment 2. Preserve the APK, API examples and a synthetic database snapshot for the upgrade drill.

**Pass when** a device walkthrough shows Alex can identify the lesson, hear uncertainty, reach retry and understand the final outcome without colour. A repeated state emission must not cause another success announcement. Record device, assistive technology, font scale, steps and actual observations. Keep automated and manual evidence separate.

**Agent review.** Ask for a review from a screenshot alone. Compare it with the semantics tree and what was actually spoken. Document one conclusion the image cannot support.

**Further work.** Choose a start and end event for booking history. Use [the repeatable measurement exercise](https://pachulski.dev/course/perf/chapter-measure-a-real-user-journey) and [Macrobenchmark lab](https://developer.android.com/codelabs/android-macrobenchmark-inspect). Compare runs on the same device, build and compilation mode.

[Continue to shared clients](03-kmp.md)
