package lastslot

/** One user intent. Keep all three values stable across retries. */
data class Command(val user: String, val slot: String, val key: String)

/** Local callback identity. The adapter sends the key and slot under the matching account. */
data class Attempt(val command: Command, val number: Int = 1)

sealed class Reply(val status: Int) {
    data class Booked(val bookingId: String) : Reply(201)
    object SlotTaken : Reply(409)
    object KeyReused : Reply(422)
}

sealed class Booking {
    object Ready : Booking()
    data class Pending(val attempt: Attempt) : Booking()
    data class Unknown(val attempt: Attempt) : Booking()
    data class Resolved(val command: Command, val reply: Reply) : Booking()
}

sealed class Event {
    data class Submit(val command: Command) : Event()
    data class LostReply(val attempt: Attempt) : Event()
    data class Received(val attempt: Attempt, val reply: Reply) : Event()
    object Restored : Event()
    object Retry : Event()
}

/** Save state first. If the save fails, discard this transition and do not send. */
data class Transition(val state: Booking, val sendAfterSave: Attempt? = null)

private fun enqueue(attempt: Attempt) = Transition(Booking.Pending(attempt), attempt)

/** One reducer per logical booking. Process events serially. */
fun Booking.reduce(event: Event): Transition = when (this) {
    Booking.Ready -> if (event is Event.Submit) enqueue(Attempt(event.command)) else Transition(this)
    is Booking.Pending -> when {
        event == Event.Restored || event == Event.LostReply(attempt) ->
            Transition(Booking.Unknown(attempt))
        event is Event.Received && event.attempt == attempt ->
            Transition(Booking.Resolved(attempt.command, event.reply))
        else -> Transition(this)
    }
    is Booking.Unknown -> when {
        event == Event.Retry -> enqueue(attempt.copy(number = attempt.number + 1))
        event is Event.Received && event.attempt == attempt ->
            Transition(Booking.Resolved(attempt.command, event.reply))
        else -> Transition(this)
    }
    is Booking.Resolved -> Transition(this)
}
