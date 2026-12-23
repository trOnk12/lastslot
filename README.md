# LastSlot · Build it yourself

This branch is the starting line. It contains the brief and review instructions only. You choose the design, create the project, write the tests and implement every feature. Your first pull request can start from an empty directory.

[24-week syllabus](https://github.com/trOnk12/lastslot/blob/main/ROADMAP.md) · [First assignment](https://github.com/trOnk12/lastslot/issues/1) · [Review process](https://github.com/trOnk12/lastslot/blob/main/docs/ai-workflow.md)

## Day 1 · One booking, no reply

A tutor has one lesson left on Tuesday at 18:00. Alex presses Book. The connection drops before the phone receives any answer. Sam wants the same lesson.

**On paper or a phone, before opening your editor** — Write two plausible histories that would look identical to Alex. For each, answer three questions.

1. What could the tutor see in the schedule?
2. Can Sam still get the lesson?
3. What can Alex’s phone safely say right now?

**One project, one daily checklist.** Open [week 01](https://github.com/trOnk12/lastslot/blob/main/docs/weeks/01-backend.md#week-01). Start the first hour with [four retry attempts](https://github.com/trOnk12/lastslot/blob/main/docs/interview/kotlin.md#k01). Use that same synthetic history in today's Kotlin work. Keep your timed answers and personal notes private. The [interview guide](https://github.com/trOnk12/lastslot/blob/main/docs/interview/README.md) explains how to practise.

**At the keyboard** — Create a minimal Kotlin project yourself. Make the smallest executable example of the situation. Write a failing test before implementing the first behaviour. No service, Android SDK, database, external model or paid account is required for this first exercise.

**Acceptance** — A missing reply alone cannot produce a definitive success or rejection. Your test should fail if a future change makes that assumption. Include the failing observation, the passing command and one thing your example cannot establish.

**Review** — Close the editor and explain the two histories. Only then ask for a challenge to your reasoning. Keep the assessment record honest about who wrote and reviewed what.

## Keep your work separate

Use a branch of your own based on this one, for example `my-build`. Keep that branch as the integration branch for your future feature pull requests. Check the target branch before merging. The repository’s `main` branch contains the course and optional worked examples. You never need to merge those examples into your project.

If you only have a phone today, write the two histories and one expected result. The first programming session needs access to a Kotlin toolchain. Do not count the exercise as tested until you have actually run it.

[How to clone just this branch](https://git-scm.com/docs/git-clone) · [Kotlin setup](https://kotlinlang.org/docs/command-line.html) · [GitHub flow](https://docs.github.com/en/get-started/using-github/github-flow)
