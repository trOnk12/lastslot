# What has actually run?

These are optional reference experiments on the main branch. They do not measure a learner’s implementation. These checks cover separate components. There is no end-to-end network test yet.

| Experiment | Observation on 22 December 2026 | Remaining gap |
| --- | --- | --- |
| [Browser lab](../lab/index.html) | Checked both endings, compare, reset and approval order with a local script. Inspected narrow and wide layouts in an embedded Chromium renderer. | No device or screen reader test. The network failure is simulated. |
| [Kotlin](../shared/README.md) | Three check groups passed on Kotlin/JVM 2.1.20 with Java 21. | The checks inject replies. Process death and persistent writes still need a device test. |
| [PostgreSQL](../database/README.md) | Six tests passed in local mode on PostgreSQL 17.12. Two race tests block separate sessions before releasing them together. | The Docker path and HTTP transport have not been verified. |
| [Assistant](../assistant/README.md) | Four unit tests passed. The literal matcher got 9 of 12. A recorded agent response got 12 of 12. | Descriptive case IDs leaked hints. An always-ask answer can pass the CLI. See [limitations](../assistant/README.md#known-limitations-to-reproduce). |

The initial implementation, test design, review and documentation were AI-assisted. The local results above were obtained by running the checks during setup. They do not represent independent human review. The [GitHub workflow](../.github/workflows/checks.yml) is manually triggered. It uses no model credentials. Local results and hosted checks are tracked separately.

## Can the tests catch a bad implementation?

A useful way to review agent-written code is to introduce the mistake that most worries you in a temporary copy. Predict the failing assertion first.

In the [reducer](../shared/src/commonMain/kotlin/lastslot/Booking.kt), change the retry branch in a scratch copy to create a fresh key.

```kotlin
event == Event.Retry -> enqueue(
    attempt.copy(command = attempt.command.copy(key = "a2"), number = attempt.number + 1)
)
```

The deliberately broken copy compiled. The [lostConfirmation check](../shared/src/jvmTest/kotlin/lastslot/BookingChecks.kt) failed at the comparison between the expected second attempt and the actual transition. The unchanged reducer passed. The [database check](../database/check.py) explains the user-visible consequence. A fresh key returns a conflict while Alex's original booking still exists.

This was a deliberate mutation. It would be misleading to describe it as a production incident or an accidental suggestion from an agent.

## What to verify next

1. Switch from Alex to Sam while the command is queued. Ensure the wrong account cannot send it.
2. Run the same command through a real HTTP adapter. Terminate the connection after commit, before any response bytes.
3. Restart a real client and verify its recovered booking ID against database state. Capture one trace covering both attempts.
