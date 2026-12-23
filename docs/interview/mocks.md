# Timed practice interviews

[Daily plan](../../ROADMAP.md#choose-a-week) · [Private scorecard](README.md#scorecard) · [Kotlin setup](https://kotlinlang.org/docs/command-line.html)

**Use one card per sitting.** Have a partner reveal only the current prompt, or expand the sections yourself as the timer runs. Work in English. Use zero-based indices throughout. A mock uses 45 minutes without AI, search, completion or a compiler. Save the original answer before verification. These are invented problems with practice timings.

- **T** — Spend minutes 0–5 clarifying, 5–10 comparing approaches and 10–30 writing Kotlin in a blank document. At minute 30 reveal the Android change. Spend 10 minutes adapting and the final 5 tracing a case and defending time, space and an Android trade-off.
- **B** — Spend 5 minutes selecting a real incident and stating the decision, then 15 in conversation about actions, alternatives and impact. At minute 20 reveal the change. Spend 15 minutes on it, then 10 on challenges, a concise reflection and questions for the interviewer. Alone, pause to ask “What evidence supports that?” and “What did the other person see?” Avoid a 45-minute monologue.
- **R** — Use the T timing with a second coding requirement in place of the Android discussion. Use your final 5 minutes to trace the changed code.

**After the timer**, allow 15 minutes. Open the last section for that card. Compile the exact frozen Kotlin and run your own tests for a coding mock. Score the frozen attempt, record any help, then plan a retry. If you've already seen a card, ask a partner for an original variant before counting it as unseen. Never use questions from a real interview. Return to the linked project day. Carry one general lesson into its test or release decision. If the problem was deliberately unrelated, explain the limit of the analogy and continue with the planned check. Keep the timed solution out of the app.

## T1

[Return to day 005](../weeks/01-backend.md#week-01)

<details>
<summary>Start the clock and open the prompt</summary>

An Android app receives a list of booking notifications in delivery order. Each has a user ID, booking ID and nonnegative integer version. For the active user, keep one record per booking with the highest version. Order them by when each booking first appeared for that user. Equal versions mean identical content for that user and booking. Write the Kotlin function.
</details>

<details>
<summary>Minute 30 · Change</summary>

A refresh for Alex completes after Sam has logged in. Both users can have the same booking ID. Show where the function belongs and which additional condition prevents a stale render.
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

For active A, trace A/x/2, B/x/9, A/y/1, A/x/1, A/y/3. Expect A/x/2 then A/y/3. Test an empty list and an unknown user. Can the UI still change after you checked the user?

[Kotlin maps](https://kotlinlang.org/docs/map-operations.html) · [A1](android.md#a1)
</details>

## B1

[Return to day 010](../weeks/01-backend.md#week-02)

<details>
<summary>Start the clock and open the prompt</summary>

Describe a time you led a change outside your job description. What would have happened if you had waited?
</details>

<details>
<summary>Minute 20 · Change</summary>

A teammate believes you took over their work. How would they describe the incident? Now suppose that happens on a release with a serious accessibility problem. How do you share responsibility?
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

Name one thing you initiated, one thing someone else decided, one user-visible outcome and one aspect you would handle differently.

[Influence practice](leadership.md#l1)
</details>

## T2

[Return to day 015](../weeks/01-backend.md#week-03)

<details>
<summary>Start the clock and open the prompt</summary>

The app needs the first common time for a lesson of exactly d positive minutes. Two calendars each contain sorted, non-overlapping free intervals in a single day. Each has positive length, endpoints are integer minutes and the end is excluded. Adjacent free intervals in the same calendar have already been combined. Return the earliest start or no result. Avoid comparing every pair.
</details>

<details>
<summary>Minute 30 · Change</summary>

Calendar updates arrive while the user is looking at the result. Explain how you keep the suggestion current and why the shown time might still be unavailable on confirmation.
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

For [0,5), [8,17) against [5,8), [10,16), d = 6 gives 10. For d = 7 there is no result. Trace what happens when two intervals end together.

[Moving boundaries](https://usaco.guide/silver/two-pointers) · [A4](android.md#a4)
</details>

## B2

[Return to day 020](../weeks/01-backend.md#week-04)

<details>
<summary>Start the clock and open the prompt</summary>

Tell me about a piece of feedback that was difficult to hear. What did you do during the conversation, and what did you do afterwards?
</details>

<details>
<summary>Minute 20 · Change</summary>

In a hypothetical version, a less experienced colleague gives feedback you consider only partly fair. How would you test that belief? Returning to the real incident, describe a later occasion when the feedback affected your behaviour.
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

Check for a specific change someone else could have observed. State whether you actually sought follow-up feedback and what remains uncertain.

[Conflict](leadership.md#l2) · [Growth](leadership.md#l5)
</details>

## T3

[Return to day 025](../weeks/02-android.md#week-05)

<details>
<summary>Start the clock and open the prompt</summary>

A device records failures as (endpoint, minute) in nondecreasing minute order. Every record counts. Return the first input index at which any one endpoint has at least three failures in the inclusive range `[minute − 4, minute]`. Endpoint strings are case sensitive. Nonnegative minutes fit in Long. Return no index if it never happens.
</details>

<details>
<summary>Minute 30 · Change</summary>

Events now arrive one by one while the app stays open for days. Describe what you retain, when memory can be released and how to keep processing off the UI thread.
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

For a@0, b@1, a@4, a@5 there is no trigger. Append a@5 and expect index 4. Check three failures at the same instant, multiple endpoints and an idle gap.

[Kotlin queues](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-array-deque/) · [A6](android.md#a6)
</details>

## B3

[Return to day 029](../weeks/02-android.md#week-06)

<details>
<summary>Start the clock and open the prompt</summary>

Describe a risky technical decision you made with incomplete data. What was your best alternative? What information did you choose to wait for?
</details>

<details>
<summary>Minute 20 · Change</summary>

Half the team wants to ship. A reliable reversal is possible for the app but impossible for a particular data migration. How does that change your decision, and who needs to know?
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

Separate the historical answer from the hypothetical. Include a point at which you would stop, the affected people, a communication route and a way to verify recovery.

[Ambiguity](leadership.md#l3) · [Mistakes](leadership.md#l4)
</details>

## T4

[Return to day 030](../weeks/02-android.md#week-06)

<details>
<summary>Start the clock and open the prompt</summary>

Each worker reports a batch of successful syncs as an ascending list of distinct positive sequence numbers. You receive k such lists. The same number may appear on different lists. Output the globally ascending sequence once per number. Inputs are read-only iterators, total length N. Aim for O(k) extra memory excluding output.
</details>

<details>
<summary>Minute 30 · Change</summary>

The first page can be cancelled midway while a user navigates away. Explain how the caller can stop consumption and what happens to partial results after a restart. How do you avoid retaining a screen?
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

For [1,4,8], [], [1,2,8], [2,3], expect [1,2,3,4,8]. Test zero lists. Account for time spent inspecting empty sources, duplicate values and every entry consumed.

[K07](kotlin.md#k07) · [A2](android.md#a2) · [A3](android.md#a3)
</details>

## B4

[Return to day 034](../weeks/02-android.md#week-07)

<details>
<summary>Start the clock and open the prompt</summary>

Pick a project where you helped another engineer become more effective. Explain the problem through their eyes. Which part would they say you got wrong?
</details>

<details>
<summary>Minute 20 · Change</summary>

A new engineer now wants approval for an AI-assisted change you cannot reproduce locally. The deadline is close. How will you decide what to ship, what to teach and what to postpone?
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

Identify the individual's growth, any burden you added and your evidence. Describe one independent check you would request and what would change your position.

[Development and ownership](leadership.md#l5)
</details>

## T5

[Return to day 035](../weeks/02-android.md#week-07)

<details>
<summary>Start the clock and open the prompt</summary>

The app stores offline changes on a rectangular map. Each cell is either pending or clean. Count separate groups of pending cells and return the size of the largest group. Cells touch horizontally or vertically. Read the grid without modifying it. A grid can contain up to one million cells and may be empty.
</details>

<details>
<summary>Minute 30 · Change</summary>

The device runs low on memory. A single group could be a very long corridor. Explain the worst-case memory footprint on Android, how cancellation works and how you would avoid displaying a result for an old grid.
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

Rows 110, 010, 001 have two groups, largest 3. Empty and all-clean grids give (0,0). Test one very long row and disconnected corners.

[Graph traversal](https://algs4.cs.princeton.edu/41graph/) · [A6](android.md#a6)
</details>

## Later round

Reserve these two coding-only exercises for separate sessions after week 7.

## R1

[Return to day 036](../weeks/02-android.md#week-08)

<details>
<summary>Start the clock and open the prompt</summary>

A monitoring tool records signed Int corrections to a daily count. Find the longest nonempty contiguous block whose total is zero. Return its start index and length, preferring the earliest start, or no result. At most 100,000 values. Explain your complexity before you code.
</details>

<details>
<summary>Minute 30 · Change</summary>

The required total changes to an arbitrary signed Int. Adapt the function. What can overflow?
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

For [3,−1,−2,4,−4,7] and zero, expect (0,5). For [2,−2,3,−3,9] and 9 expect (0,5). Trace a list with no match and a list of all zeroes.

[K01](kotlin.md#k01) · [Numeric types](https://kotlinlang.org/docs/numbers.html)
</details>

## R2

[Return to day 037](../weeks/02-android.md#week-08)

<details>
<summary>Start the clock and open the prompt</summary>

A service receives a rooted binary tree with a unique integer ID at each node. Return the shortest number of edges from a specified existing node to any leaf of the original tree. Travel is allowed toward a parent or a child. Nodes have only child links. The tree has at most 100,000 nodes.
</details>

<details>
<summary>Minute 30 · Change</summary>

What if thousands of different starting IDs are queried on the same immutable tree? Explain the preprocessing you would consider and what it costs.
</details>

<details>
<summary>After 45 minutes · Checks and reading</summary>

For a root with children L and R, L with children X and Y, and X with one leaf Z, starting at X gives 1 and starting at L gives 1. Now extend the chain below X by four edges. From X, verify the closest leaf is reached through X’s parent in 2 edges. A one-node tree has distance 0.

[K09](kotlin.md#k09) · [K11](kotlin.md#k11)
</details>

[Score the attempt](README.md#scorecard) · [Back to the daily plan](../../ROADMAP.md#choose-a-week)
