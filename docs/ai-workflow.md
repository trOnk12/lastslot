# Learn to direct and review AI while writing your own code

[Roadmap](../ROADMAP.md) · [First assignment](https://github.com/trOnk12/lastslot/issues/1) · [Assessment rubric](assessments.md)

The default on [the learner branch](https://github.com/trOnk12/lastslot/tree/from-scratch) is read-only coaching. You own the design, source code, tests, commits and release decision. You can practise using an agent without giving it the implementation.

## During interview practice

For the [first hour of the project day](interview/README.md), close the assistant before the timer starts. Freeze your answer and mark any help received. Afterwards, use the [review prompt](interview/README.md#preparing-responsibly) on the invented exercise. Keep assessment materials, real interview questions and personal stories out of AI tools.

## Connect the timed attempt to the build

Before using a tool, decide what the attempt changes in your project. Give the reviewer a synthetic history, your prediction and the observed result. A review finding earns a place in the same change only after you verify it. Carry that regression into the next applicable release. Keep private reflections outside Git.

> I wrote this check after a LastSlot practice exercise. Ask me which assumption changes when a second client or a restarted process appears. Wait for my answer. Review my own test for one gap. Give me a counterexample without editing the implementation or test.

## One complete review loop

1. **Predict before opening an agent.** Write two possible server histories after one lost response. State what the client observed and what you still cannot know. Write a failing assertion yourself.
2. **Ask for questions.** Use the first prompt below. Respond from memory before reading any suggested material.
3. **Implement and test.** Inspect the diff. Explain the effect of removing your most important condition. Try that change on a temporary branch. Read [a passing test that missed a duplicate](https://pachulski.dev/learning/one-tap-two-trips) and [the limits of mutation testing](https://pachulski.dev/measured/004-ai-written-tests/).
4. **Request a bounded review.** Give the reviewer the requirement and your diff. Ask for the strongest counterexample. Verify every claim. [Google’s code review checklist](https://google.github.io/eng-practices/review/reviewer/) and [GitHub’s AI review exercise](https://docs.github.com/en/copilot/tutorials/review-ai-generated-code) make useful standards.
5. **Leave evidence.** Keep a trace or failed assertion, your change, the repeated result and one residual risk. If the reviewer was wrong, explain why. If the agent found nothing, say that. Never invent a review story.

### Before code

> I am the programmer. Do not edit files or show a solution. Ask me one question about a way my requirement could fail. Wait for my prediction before asking the next question. Do not inspect reference implementations.

### After your first attempt

> Review only my diff and this acceptance criterion. Give the highest-impact finding first. Name the affected file, a concrete sequence of events, what the user would see and the check that could disprove your claim. Distinguish observed behaviour from guesses. No patch.

### When stuck

> Give one hint or one primary reading. Do not provide pseudocode. Ask me to predict what happens if I change a single event. Stop there.

### During a fault drill

> Here is a redacted synthetic trace. Separate facts from hypotheses. What additional observation would distinguish the two most likely causes? Do not assume a server commit just because a client timed out.

## How to increase difficulty

| Weeks | Use the agent for | You must verify |
| --- | --- | --- |
| 01–04 | Question a specification or propose a race timeline | The failing test, committed rows and HTTP outcomes |
| 05–08 | Challenge a lifecycle or accessibility claim | Device observations, focus and speech, beyond screenshots |
| 09–12 | Review shared versus platform-specific work | Executed tests on named targets and an old client |
| 13–16 | Trace authority and replay after a crash | Real token checks, provider records and rollback evidence |
| 17–20 | Critique evaluation design and interpret a read-only trace | Held-out evidence, unavailable data and the final release decision |
| 21–24 | Generate competing diagnoses from incomplete evidence | A discriminating measurement, recovery run and postmortem |

**Tool setup.** Review [Claude Code’s workflow guidance](https://code.claude.com/docs/en/best-practices) and [project memory imports](https://code.claude.com/docs/en/memory) or [Codex project instructions](https://developers.openai.com/codex/guides/agents-md/). The learner branch contains mentoring instructions. Confirm a tool actually loaded them before sharing a task. Instructions do not enforce permissions. Keep secrets, live records and private learner data out of prompts and fixtures. Use a read-only session when available.

**Independent checkpoint.** Once per week, reproduce the core behaviour without an assistant, then explain what would break if a dependency vanished. Once per block, invite a human engineer to review a small change if possible. Count only feedback that actually happened.
