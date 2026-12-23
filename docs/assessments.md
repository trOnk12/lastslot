# Six release assessments

[Roadmap](../ROADMAP.md) · [AI review practice](ai-workflow.md)

Use these to test whether someone else could trust the change. Every fourth week, freeze a candidate and rerun the previous assessments that still apply. Keep older builds isolated with synthetic data. Never retain a test identity bypass in a deployed system for compatibility.

## Evidence required each time

- [Tag the commit](https://git-scm.com/book/en/v2/Git-Basics-Tagging) you actually tested. Record OS, tool versions, data seed and one clean setup path.
- Show a normal result and a control that should go differently. Attach the smallest failing test or exact device procedure, then the result after the fix.
- Include one [decision and trade-off](https://pachulski.dev/course/system-design/14-design-review), a rollback or recovery route and the remaining uncertainty.
- Give a reviewer a fresh checkout and the symptom only. Record where they needed help. If no one is available, make a clean self-run. Identify self-review, AI review and human review separately.
- Close the editor. In ten minutes, redraw the flow, name the authoritative state, explain one rejected approach and answer a changed requirement. Revisit the earlier prediction, name who would be affected and show what evidence changed your decision. A reviewer can use [Google’s review guide](https://google.github.io/eng-practices/review/reviewer/).

**Pass** when the core observations hold, prior guarantees still hold, and a fresh run reproduces them. **Revise** when a required invariant fails. **Unverified** when the proof depends on missing infrastructure, a live model or another person. Mark individual checks separately. A polished recording cannot substitute for a failed assertion.

## 1 · The second API process

[Week 04](weeks/01-backend.md#week-04) · [Transaction isolation](https://www.postgresql.org/docs/17/transaction-iso.html) · [Concurrency checks](https://pachulski.dev/course/backend-ops/02-test)

Route requests through two service instances sharing one fresh PostgreSQL database. Run 20 distinct actor/key pairs against one free occurrence. Expect one creation, 19 conflicts and 20 recorded outcomes. Reset. Run 20 copies of one intent and expect 20 matching creation receipts with one booking ID. Reuse the key with a different valid slot. Verify 422 and no second write.

**Change request.** Run the same failure after commit and before commit. The user has no response both times. Show the two different eventual winners, including the first client’s recovered state. At this release, use a test client for restart recovery. Demonstrate actual phone process recovery at assessment 2.

**During the ten-minute defence** · Return to [K04](interview/kotlin.md#k04). How could twenty HTTP successes and one new booking both be correct? Explain what the client timing measurement cannot establish.

## 2 · The shared phone

[Week 08](weeks/02-android.md#week-08) · [Process death](https://pachulski.dev/course/android/22-when-the-process-is-gone) · [Manual accessibility testing](https://developer.android.com/guide/topics/ui/accessibility/testing)

Remove the background process at three points — before send, after server commit and after response before local save. Relaunch under the original user and then under a different user. Capture the old and new process IDs. Recover one booking under the right identity. A failed initial save must result in zero transmissions.

**Change request.** The device goes online just as a TalkBack user taps retry. Demonstrate a single logical result, no cross-account disclosure and an understandable announcement. Keep the APK and a seeded database for assessment 3.

**During the ten-minute defence** · Return to [A5](interview/android.md#a5). What could still go wrong for Alex after the screen’s automated assertions pass? Demonstrate it or name the device check that would decide.

## 3 · The old app is still installed

[Week 12](weeks/03-kmp.md#week-12) · [Old-client compatibility](https://pachulski.dev/course/backend-ops/05-contract) · [PostgreSQL locking](https://www.postgresql.org/docs/17/explicit-locking.html)

Migrate seeded week 08 data and run the preserved APK in an isolated pre-authentication lab. Use the second client to cancel and rebook. The former owner’s old receipt remains historical. Current status stays correct. If the older app makes an incorrect promise, demonstrate the break and design a compatible response before claiming success.

**Change request.** Race two moves into one open slot while a stale refresh arrives. The loser keeps their source, the winner moves and only one reservation occupies the destination. Repeat with a stale version, a rollback, and both Warsaw clock transitions. Include named test reports from two targets.

**During the ten-minute defence** · Return to [K01](interview/kotlin.md#k01). After a cancellation and rebooking, which part of the old answer should remain unchanged and which part would mislead the old app?

## 4 · The worker disappears

[Week 16](weeks/04-delivery.md#week-16) · [Outbox failure windows](https://pachulski.dev/course/system-design/07-outbox) · [Expansion and contraction](https://martinfowler.com/bliki/ParallelChange.html)

From an authenticated build, revoke access while work is pending. The old receipt must stay inaccessible. Restore access for the authorised control. Stop the worker just after the provider accepts the notification. Recover the lease and count events, attempts and acceptances separately. Show the provider’s deduplication limit.

**Change request.** Replay an event gap and a malformed payload through the Java consumer. Rebuild the projection with delivery disabled. Roll back the binary while keeping the additive migration. Test pending events, old receipts and new writes. Test older API shapes with authorised credentials or an explicit upgrade path.

**During the ten-minute defence** · Return to [K07](interview/kotlin.md#k07). A worker runs twice. Which observations establish whether the user received two notifications? What remains outside your control?

## 5 · Defend a decision to disable AI

[Week 20](weeks/05-ai.md#week-20) · [Evaluation design](https://www.anthropic.com/research/demystifying-evals-for-ai-agents) · [Transaction approval](https://cheatsheetseries.owasp.org/cheatsheets/Transaction_Authorization_Cheat_Sheet.html)

Freeze the comparison before trying the candidate. Give the same unseen families to an improved parser, an always-ask control and the model. Record per-language counts, wrong proposals, invalid outputs, missed useful proposals, latency and cost. Include outages and the manual fallback. The engineering decision may be to leave the feature off. A fake proves the harness only.

**Change request.** Revoke membership, change the offer and expire an approval. Prove no unauthorised write is possible in the exercised paths. Separately recover an already committed result as the still-authorised owner. Use a read-only MCP fixture to show why the agent’s explanation needs independent evidence.

**During the ten-minute defence** · Return to [A4](interview/android.md#a4). A late model suggestion is valid for an old selection. Explain your release decision and show the check that protects the current selection.

## 6 · Someone else is on call

[Week 24](weeks/06-operations.md#week-24) · [Incident response](https://sre.google/workbook/incident-response/) · [Postmortem practice](https://sre.google/workbook/postmortem-culture/)

A reviewer receives “The booking is confirmed. No notification arrived.” Provide a tagged build and runbook. They should distinguish backlog, provider acceptance and a stale UI. Include a bounded load report with correct row counts. Restore an isolated backup and reconcile outstanding work against the fake provider before resuming.

**Change request.** The restored database has the right row count but the wrong booking IDs. Compare exact identities against your expected history. Measure loss and recovery time against targets set before the drill. Fix one issue, repeat the drill and document any help needed. Report actual tutor feedback separately from technical testing.

**During the ten-minute defence** · Return to [K03](interview/kotlin.md#k03). The backup restored the expected count. Which booking could still be wrong? Give the next engineer a way to distinguish the two histories.

## Record one assessment

| Evidence | What to write |
| --- | --- |
| Candidate | Tag, environment, seed, setup and test command |
| Prediction | One invariant and the observation that would falsify it |
| Observation | Expected and observed result, including row counts or device behaviour |
| Review | Reviewer type, most important finding, change made and repeat result |
| Decision | Pass, revise or unverified per check, with one linked artifact |
| Defence | What changed when the requirement changed, who owns recovery and why |
