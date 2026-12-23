# Curriculum review · 23 December 2026

[Roadmap](../ROADMAP.md) · [Assessment criteria](assessments.md) · [Reference experiments](verification.md)

Three AI reviewers examined backend and delivery, mobile and shared code, and AI and operations separately. A follow-up review compared the first three issues with the weekly instructions. Independent human review and a completed learner pilot remain open.

## Findings and changes

| Priority | What broke or was missing | How to check the revision |
| --- | --- | --- |
| High | Starter solutions made it unclear who was meant to write the code. | [Start on a separate branch](https://github.com/trOnk12/lastslot/tree/from-scratch). Write your own tests, implementation and first commit. |
| High | Input validation could return a generic invalid-slot error before spotting a reused key. | [Week 02](weeks/01-backend.md#week-02) distinguishes a fresh unknown slot from a changed payload on an authorised existing key. |
| High | Throwing away a SQL result could be mistaken for an end-to-end network test. | [Week 03](weeks/01-backend.md#week-03) requires a real connection fault and an independent inspection of both transaction histories. |
| High | A weekly slot label could identify multiple dates. An unconditional unique constraint would prevent rebooking after cancellation. | [Week 04](weeks/01-backend.md#week-04) introduces dated occurrences. [Week 11](weeks/03-kmp.md#week-11) tests the migration and historical receipt separately. |
| High | Paging had no input contract. Android lifecycle and accessibility claims lacked device criteria. | [Weeks 05–08](weeks/02-android.md) define the history endpoint, refresh race, real process exit and spoken-output checks. |
| High | An HTTP success replay could emit another notification. An empty queue could be confused with replayable history. | [Weeks 14–15](weeks/04-delivery.md#week-14) count state transitions and rebuild from retained events or a snapshot. |
| High | The original AI trial exposed hints in IDs. A useless always-ask answer could pass its exit-code check. | [Week 17](weeks/05-ai.md#week-17) requires a new evaluator, neutral export IDs, negative controls and held-out families. The original scorer stays available for critique. |
| High | A stale approval and a lost receipt were treated alike. | [Week 19](weeks/05-ai.md#week-19) rejects an expired new write and separately tests recovery of an already committed result. |
| Medium | An offline user could be invisible to the server. An already-taken slot could distort the load test. | [Weeks 21–22](weeks/06-operations.md) distinguish local observation from server telemetry and use fresh data per round. |
| Medium | Topics had few direct readings and the time budget left little room for verification. | Each of the 24 weeks links a relevant lesson on pachulski.dev and additional references for implementation or testing. The full-time plan reserves space for independent work and review. |

## How to maintain the course

For a new week, start with a concrete failure. State prerequisites, a falsifiable prediction, one primary teaching resource and direct implementation references. Describe what each link is for. Check the actual article and its examples, including any redirects. Use official documentation for framework behaviour, a worked example for design reasoning and a reproducible test for the final claim.

At each release, verify links and source-set names again. Keep the clean branch free of solutions. A working title or link cannot establish that an entire tutorial still builds. Record device and dependency versions alongside actual runs. Keep synthetic exercises, human observations and production results distinct.
