# Working with a coding agent

## Try a review before asking for code

Open [issue 1](https://github.com/trOnk12/lastslot/issues/1). Alex taps Book, the app dies and Sam signs in on the same phone. The pending command belongs to Alex. The credentials available when a worker wakes up belong to Sam.

Write down your prediction. Now give Claude Code, Codex or a similar tool this first task.

> Read shared/README.md, the booking reducer and its checks. Trace one account switch after a timeout. Identify the first place the client could dispatch under the wrong identity. Separate evidence in the code from guesses about future adapters. Propose two counterexamples and the smallest test for each. Do not edit files.

Check the answer. Does the reducer even know which identity is signed in? Where would a session change between a check and a send? Pick a failure and write its expected outcome yourself.

## Delegate one bounded change

> Add a failing Kotlin check for a restored command owned by Alex when Sam is signed in. Limit edits to shared/src/jvmTest. Use the existing test style and no new dependencies. Do not clear the pending command. Report the exact command and failure. If a necessary interface is missing, describe it and stop.

A compiler error from a missing interface and a failing behavioural assertion tell you different things. Define the smallest interface needed, show the bad behaviour, then use a fresh diff for the fix. For this exercise, implement the critical decision yourself. Keep the agent available for alternative designs, edge cases and review.

## Challenge the result

- **Change the timeline.** Sign out after a worker accepts a job and before the network adapter obtains credentials. Check the owner again at the actual boundary.
- **Test the test.** Reintroduce one defect in a temporary copy. Check that the intended assertion fails. [See the retry example](verification.md).
- **Read the patch aloud.** Which invariant did you protect? Who can still violate it? What would be lost if the new check were removed?
- **Compare behaviour.** An agent can propose a plausible explanation for an old callback. The trace and the test decide whether the explanation fits.
- **Record one decision.** Save the brief, the relevant diff, the command, the observed result, your reasoning and what remains uncertain. Link the PR. A fabricated rejection or incident teaches the wrong lesson.

## Example work split for a week

| Session | Your part | Useful agent role | Output |
| --- | --- | --- | --- |
| 1 · 45 min | Define the user problem and invariant | Challenge your sequence of events | A small issue and a prediction |
| 2 · 90 min | Write or review the failing test | Suggest alternate inputs | A reproducible failure |
| 3 · 2 hours | Implement the critical path and explain it | Draft repetitive adapters or fixtures | A small diff and passing tests |
| 4 · 90 min | Change one assumption and inspect the failure | Review without seeing your intended conclusion | A regression test or an explicit limitation |
| 5 · 45 min | Explain one trade-off without assistance | Ask follow-up questions | A demo, short decision note or release entry |

## Keep the two AI tasks separate

**Engineering assistant.** A coding tool can read synthetic fixtures, suggest code and run local tests under review. Keep real learner messages, credentials, personal information and production data outside its context. Review new dependencies and changes to permissions explicitly.

**Scheduling assistant.** The product experiment accepts a scheduling message and a snapshot of open times. It can propose one time or ask for clarification. The [evaluation suite](../assistant/README.md) scores this decision. The model never gets a booking credential. The future authenticated service will require an exact user-approved intent and validate availability in a transaction.

## Interview rehearsal

Ask the agent to pose one question at a time without hints. Answer on paper, then verify the answer with a runnable example.

1. What does a timeout prove? Which two server histories could have produced it?
2. Can two users submit the same key safely? Which field must the server derive?
3. Why is in-memory locking insufficient once there are two service instances?
4. When does a worker stop retrying? What happens after a process restart?
5. What can be shared across Android and iOS, and where does lifecycle handling stay?
6. A model improved from 9/12 to 12/12 on development examples. Which experiment would justify rolling it out?
