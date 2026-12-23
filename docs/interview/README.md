# Google interview practice for Android engineers

**Start now** · [First Kotlin question](kotlin.md#k01) · [Android cases](android.md) · [Leadership](leadership.md) · [Mock interviews](mocks.md) · [Back to LastSlot](../../ROADMAP.md)

You have four lesson credits worth 30, 20, 40 and 30 minutes. Find two that add up to 60. If two answers work, what would you ask before choosing one? Explain it in English before opening an editor.

This seven-week track uses LastSlot as a source of problems. Start before the app exists. You will write Kotlin, defend Android design choices under changing conditions and explain decisions from your own experience. The questions are original practice exercises. The timings and scoring below are training choices. Follow your invitation for the actual format.

## Five hours a week

Use the **first hour** of five workdays for seven weeks. This replaces the existing fundamentals hour in the [120-day plan](../../ROADMAP.md#a-working-day). Keep the remaining seven hours for engineering. You can also follow these 35 sessions independently. No starter code, paid service or live backend is required.

| Week | Five sessions in order |
| --- | --- |
| 1 | [K01 Pair](kotlin.md#k01) · [A1 State](android.md#a1) · [K02 Window](kotlin.md#k02) · [L1 Influence](leadership.md#l1) · [T1 Mixed mock](mocks.md#t1) |
| 2 | [K03 Boundaries](kotlin.md#k03) · [A2 Ownership](android.md#a2) · [K04 Peak](kotlin.md#k04) · [L2 Conflict](leadership.md#l2) · [B1 Leadership mock](mocks.md#b1) |
| 3 | [K05 Nesting](kotlin.md#k05) · [A3 Concurrency](android.md#a3) · [K06 Lists](kotlin.md#k06) · [L3 Ambiguity](leadership.md#l3) · [T2 Mixed mock](mocks.md#t2) |
| 4 | [K07 Dispatch](kotlin.md#k07) · [A4 Networking](android.md#a4) · [K08 Calendar](kotlin.md#k08) · [L4 Mistakes](leadership.md#l4) · [B2 Leadership mock](mocks.md#b2) |
| 5 | [K09 Hierarchy](kotlin.md#k09) · [A5 UI](android.md#a5) · [K10 Prefix](kotlin.md#k10) · [L5 Growth](leadership.md#l5) · [T3 Mixed mock](mocks.md#t3) |
| 6 | [K11 Transfers](kotlin.md#k11) · [A6 Runtime](android.md#a6) · [K12 Dependencies](kotlin.md#k12) · [B3 Leadership mock](mocks.md#b3) · [T4 Mixed mock](mocks.md#t4) |
| 7 | [K13 Routes](kotlin.md#k13) · [A7 Battery](android.md#a7) · [K14 Budget](kotlin.md#k14) · [B4 Leadership mock](mocks.md#b4) · [T5 Mixed mock](mocks.md#t5) |

For a later coding round, keep [two further 45-minute questions](mocks.md#later-round) unopened. Use two subsequent first-hour slots. If the interview is brought forward, try K01, A1, L1, T1 and B1 first, then spend the remaining sessions on the weakest area. If the date moves back, practise unseen variants instead of memorising earlier answers.

## How to use one hour

- **Kotlin** — 5 minutes to clarify, 5 to explain a simple approach and its cost, 20 to write real Kotlin, 10 to trace it, 5 for the change. Freeze your answer at 45 minutes. Use the final 15 to compile, test, read the relevant section and record one weakness.
- **Android** — Draw the sequence for 10 minutes, write one small Kotlin boundary for 15, defend the change for 10, design a test that could prove you wrong for 10. Spend 15 checking a claim against the linked guide or a device. Label an unrun test as proposed.
- **Leadership** — Use the [spoken exercise](leadership.md#practice). Share real actions and verifiable outcomes. Keep private details out of the repo.
- **Mock** — Start the timer before revealing the prompt. Spend 45 minutes in English without completion, a compiler, web searches, notes or AI. Use 15 minutes afterwards for the [scorecard](#scorecard). Follow any agreed accommodations.
- **Phone only** — Record a two-minute explanation of an ordinary practice prompt to yourself. Trace the smallest counterexample. Log it as spoken practice. Complete the coding attempt with a keyboard later.

If a task fails, use the first five minutes of a drill about 48 hours later to reproduce the specific mistake from memory. For a full rewrite, replace an upcoming ordinary drill and move that drill to the next free slot. Keep mock timers intact. One week later, change the input or constraint and check that the lesson transfers.

## Scorecard

Use this scale after each mock to choose the next exercise. This is a practice rubric, independent of any employer’s scoring. For a spoken drill, assess only the rows you attempted and skip the total. Score each row **0** for missing or incorrect, **1** for partial, late or prompted, **2** for independent and demonstrated within time. Record compiler fixes separately. If the result is wrong, record a retry regardless of the total.

| Evidence | Technical | Leadership |
| --- | --- | --- |
| Framing | State the input, output and disputed assumption | Name the stakes, people and decision |
| Reasoning | Explain why it works and what it costs | Compare two credible options and their effects |
| Execution | Write correct Kotlin and name the Android owner when applicable | Specify what you personally did or would do |
| Verification | Trace a boundary and a failure, test after time | Give evidence of impact or a way to check a proposed action |
| Adaptation | Revise for the changed constraint, explain the trade-off | Handle disagreement or new facts, explain what changed |

Copy this line into a **private** log and fill it in after each mock.

> Card `___` · Minutes `___` · Scores `___` / `___` / `___` / `___` / `___` · Help used `___` · First error or unsupported claim `___` · Smallest check `___` · Fix after time `___` · Retry date `___`

Review a skill less often once you can handle two different prompts independently, each with at least 8/10, full execution marks and no zero. For coding, the frozen version must also compile and pass your cases. Keep technical and leadership results separate. In weeks 6 and 7 compare both pairs of mocks and name the next gap even if the totals improved. In the last 24 hours, favour a familiar warm-up and an equipment check. Move the last mock earlier if necessary.

## Preparing responsibly

Watch [Google's coding guidance](https://www.youtube.com/watch?v=6ZZX9iIgFoo) and [leadership guidance](https://www.youtube.com/watch?v=2Cr3-et4xkI) **after** your baseline attempts. Pause the [example interview](https://www.youtube.com/watch?v=XKu_SEDAykw) before each change and make your own prediction. Use the [virtual interview checklist](https://services.google.com/fh/files/misc/general_virtual_interviews_candidate_resource.pdf) to test your computer, microphone, camera and connection in advance.

Keep assessment links, deadlines, employer stories and recruiting messages private. Check your invitation as soon as it arrives. Complete official assessments and interviews independently, without AI. Never share real interview questions. The [project AI workflow](../ai-workflow.md) resumes after a practice attempt, using only synthetic exercises.

> After-practice reviewer prompt — Review only my frozen answer to this invented exercise. Ask one question about a likely failure and wait for my answer. Then give the smallest counterexample you can justify. No solution, patches, invented experience or hiring predictions.
