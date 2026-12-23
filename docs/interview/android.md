# Android interview cases

[Daily plan](../../ROADMAP.md#choose-a-week) · [One-hour format](README.md#how-to-use-one-hour) · [Scorecard](README.md#scorecard)

Start with the exact order of events. Draw which object owns the state, which thread does the work, where the data survives and what the user sees. Write a narrow piece of Kotlin from memory. You can model the Android boundary with a fake. Keep device claims separate from observations made on the JVM. Some cases arrive before you have an Android app. Predict the behaviour with a sketch or a small fake now, then check it on the device during the linked build week. Correct your earlier prediction when the device disagrees.

## A1

[Return to day 002](../weeks/01-backend.md#week-01)

**A receipt disappears.** Alex books, rotates the phone and backgrounds the app. The process dies before the reply. A notification later opens the lesson. Explain separately what survives recomposition, recreation, process death with a restored task and a fresh launch. Which state belongs with the UI, which belongs on disk and which needs a server decision?

Write the Kotlin boundary that restores one pending request without silently submitting it again. Distinguish a saved filter, a selected lesson ID and a pending write. Compare Room, DataStore and saved UI state for these jobs.

**Change** — Sam signs in on the same device before the notification opens. Trace the Intent and back stack. Propose a test where navigating Back would reveal the wrong account. Explain why rotating the screen alone would miss a bug.

[Process death](https://pachulski.dev/course/android/22-when-the-process-is-gone) · [Saving UI state](https://developer.android.com/topic/libraries/architecture/saving-states) · [Room](https://developer.android.com/codelabs/basic-android-kotlin-compose-persisting-data-room) · [DataStore](https://developer.android.com/topic/libraries/architecture/datastore) · [Intents](https://developer.android.com/guide/components/intents-filters) · [Back stack](https://developer.android.com/guide/navigation/backstack) · [Build in week 5](../weeks/02-android.md#week-05)

## A2

[Return to day 007](../weeks/01-backend.md#week-02)

**A screen that stays alive.** A process-wide booking repository calls an Activity to show confirmation. Rotate ten times and a heap snapshot retains old screens. Draw the shortest plausible ownership chain. Explain which components you would inject, their Hilt lifetimes, where a Context is required and how the UI observes results.

Write a small repository contract and a consumer that can be tested without an Activity. Justify one interface you kept and one dependency you would remove.

**Change** — Two windows display the same lesson. Closing one must release its screen resources without cancelling work needed by the other. Describe what a heap dump could establish and one observation needed to check the fix.

[ViewModel lifetime](https://pachulski.dev/course/android/21-the-viewmodel-outlives-the-screen) · [Hilt scopes and Context qualifiers](https://developer.android.com/training/dependency-injection/hilt-android) · [Heap evidence](https://pachulski.dev/course/perf/09-what-a-heap-dump-proves) · [Capture a heap dump](https://developer.android.com/studio/profile/capture-heap-dump) · [Build in week 10](../weeks/03-kmp.md#week-10)

## A3

[Return to day 012](../weeks/01-backend.md#week-03)

**Two senders wake up.** A user taps Retry as a WorkManager job wakes. Both observe the same pending row. Show an interleaving that duplicates a send. Compare a lock, a serial dispatcher and a persistent claim. What failure is still possible after a successful HTTP request?

Write the Kotlin contract for claiming work and the smallest coroutine test that forces the race. State when cancellation propagates, what can change across suspension and how an observer leaving the screen affects work.

**Change** — The session switches after the claim and before credential lookup. Show the trace you need to rule out sending Alex's request under Sam. Explain which guarantee survives process restart and which must be enforced remotely.

[Lost updates](https://pachulski.dev/course/jvm/04-shared-counter) · [Threads, coroutines and Flow](https://pachulski.dev/course/android/chapter-threads-coroutines-and-flow) · [Shared mutable state](https://kotlinlang.org/docs/shared-mutable-state-and-concurrency.html) · [Coroutine testing](https://developer.android.com/kotlin/coroutines/test) · [Build in week 6](../weeks/02-android.md#week-06)

## A4

[Return to day 032](../weeks/02-android.md#week-07)

**An old response wins.** History page 2 starts loading. A refresh completes with a newer version while the old page is still in flight. Its late response contains a cancelled lesson as confirmed. Trace the API, local transaction, RemoteMediator, PagingSource and UI. State what orders versions and which parts of the cache can change together.

Write a Kotlin decision function for accepting a page given the account, query and current generation. Explain how you would make the check and write safe if a refresh can race them.

**Change** — Distinguish a timeout, a rejected credential and a certificate validation failure. Explain which calls you would retry, how stale data is labelled, what TLS verifies and how you would diagnose a trust failure without disabling validation.

[Cursor ordering](https://pachulski.dev/course/system-design/05-history) · [Paging with a network and database](https://developer.android.com/topic/libraries/architecture/paging/v3-network-db) · [Offline data](https://developer.android.com/topic/architecture/data-layer/offline-first) · [TLS and trust](https://pachulski.dev/course/security/08-tls-the-blocks-together) · [Android network security](https://developer.android.com/privacy-and-security/security-ssl) · [Build in week 7](../weeks/02-android.md#week-07)

## A5

[Return to day 017](../weeks/01-backend.md#week-04)

**TalkBack announces the wrong lesson.** A Compose list inside a View-based screen reorders after refresh. A user selected 18:00. Focus moves and the announcement describes 19:00. Draw the View hierarchy, composition and semantics tree. What might a visual screenshot miss?

Write the small Kotlin UI boundary that owns selection. Sketch one Compose test using a stable user-observable property. Say when to use a host Activity in the test. Trace how keys, remembered state and effect lifetime interact when the order changes.

**Change** — The semantics assertion passes but a real listener hears two conflicting announcements. Describe a manual TalkBack check, a second change that could disprove your diagnosis and the evidence you would include in a review.

[Identity and effects](https://pachulski.dev/course/compose/chapter-trace-identity-effects-and-accessible-output) · [A selection failure](https://pachulski.dev/learning/android-talkback-selection) · [View hierarchies](https://developer.android.com/develop/ui/views/layout/declaring-layout) · [Compose tests](https://developer.android.com/develop/ui/compose/testing) · [Accessibility tests](https://developer.android.com/guide/topics/ui/accessibility/testing) · [Build in week 8](../weeks/02-android.md#week-08)

## A6

[Return to day 022](../weeks/02-android.md#week-05)

**The first scroll stalls.** The app receives 10,000 rows, builds a sorted copy every time the selected row changes and formats each visible timestamp. Frames stall. A teammate suspects the network. Separate CPU work, allocation pressure, main-thread blocking and excessive recomposition. Name an observable signal for each.

Write Kotlin for one transformation boundary. Keep cancellation, input ownership and output order explicit. Estimate runtime and additional space. Explain what you would measure before recommending a new dispatcher, cache or list structure.

**Change** — The median improves but the slowest frames worsen on a low-memory device. Specify a repeatable comparison with fixed data, build type, device and interaction. Explain what would justify reverting.

[Measuring a journey](https://pachulski.dev/course/perf/chapter-measure-a-real-user-journey) · [Compose phases](https://developer.android.com/develop/ui/compose/performance/phases) · [Android memory](https://developer.android.com/topic/performance/memory) · [ANRs](https://developer.android.com/topic/performance/issues/anr) · [Macrobenchmark lab](https://developer.android.com/codelabs/android-macrobenchmark-inspect) · [Build in week 8](../weeks/02-android.md#week-08)

## A7

[Return to day 027](../weeks/02-android.md#week-06)

**A phone with poor signal.** Hundreds of retries become due as connectivity returns. Some commands are stale and one user is waiting in the foreground. Define a contract for immediate work and deferrable sync. Compare freshness, battery, fairness and user control.

Write a Kotlin policy that classifies outcomes as completed, retryable, blocked on human action or still uncertain. Decide who owns the retry budget. Explain how you avoid independent layers multiplying attempts.

**Change** — The user switches to a metered network and closes the app. Describe job constraints, backoff, cancellation and how to resume partial progress. Name two measurements that could show battery improvements without hiding longer user waits.

[Work without a screen](https://pachulski.dev/course/android/chapter-work-without-a-screen) · [Defining work](https://developer.android.com/develop/background-work/background-tasks/persistent/getting-started/define-work) · [Managing work](https://developer.android.com/develop/background-work/background-tasks/persistent/how-to/manage-work) · [Network energy](https://developer.android.com/develop/connectivity/network-ops/network-access-optimization) · [Metered connectivity](https://developer.android.com/training/monitoring-device-state/connectivity-status-type) · [Build in week 6](../weeks/02-android.md#week-06)

[Back to the daily plan](../../ROADMAP.md#choose-a-week)
