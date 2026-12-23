# Did the booking go through?

Optional worked example · [Retry identity](https://pachulski.dev/course/system-design/04-retry-identity) · [When the process is gone](https://pachulski.dev/course/android/22-when-the-process-is-gone) · [Build your own model](../docs/weeks/01-backend.md#week-01)

Alex taps **Book**. The server commits the booking, then the reply disappears. The phone should say **Checking your booking**. A timeout alone cannot tell Alex whether the lesson is theirs.

## Run the checks

Use a JDK and the Kotlin command-line compiler from the project root.

```sh
kotlinc shared/src/commonMain/kotlin/lastslot/Booking.kt \
  shared/src/jvmTest/kotlin/lastslot/BookingChecks.kt \
  -include-runtime -d lastslot-checks.jar
java -jar lastslot-checks.jar
```

Expect three lines beginning with `PASS`. The checks inject server replies and reconstruct saved values in memory. The reducer uses the Kotlin standard library. The directory layout anticipates KMP. Android and iOS builds, network transport and durable storage are future work.

## How to wire the reducer

Use one state per booking intent. Process its events serially.

1. On submit, generate one key and call `Booking.Ready.reduce(Event.Submit(command))`.
2. Commit the returned state to local storage before dispatching `sendAfterSave`. If saving fails, keep the old state and skip the send.
3. Attach the exact local `Attempt` to each callback. Send the slot and the original key. Match the saved user to the signed-in account before sending. The server derives the actor from the authenticated session.
4. On timeout, dispatch `LostReply`. On startup, load the saved state and dispatch `Restored`. Either can turn a pending booking into `Unknown`.
5. Retry an unknown booking with `Event.Retry`. This increments the local attempt number and retains the command. A late reply can settle the current attempt. Earlier callbacks lose their authority when the next attempt starts.

| Server outcome | What the app can say |
| --- | --- |
| 201 with `b1`, including a replay | Your lesson is booked. |
| 409 `SLOT_TAKEN` | This request did not secure the slot. Check existing bookings. |
| 422 `KEY_REUSED` | This request changed. Stop and check the original booking. |

All three outcomes are terminal. A deliberate new booking starts a fresh reducer with a fresh key.

**Next experiment.** Save a real pending row, kill the app after the server commits, then restart it. Verify the app restores the same key and eventually shows the original booking ID. This is the first test that needs both a persistent client and a server.
