package lastslot

private val alex = Command("Alex", "tue-1800", "a1")
private val sam = Command("Sam", "tue-1800", "s1")

private fun begin(command: Command): Booking.Pending {
    val step = Booking.Ready.reduce(Event.Submit(command))
    val pending = Booking.Pending(Attempt(command))
    check(step.state == pending && step.sendAfterSave == pending.attempt)
    return pending
}

private fun Booking.ignores(event: Event) {
    check(reduce(event) == Transition(this)) { "Unexpected transition from $this for $event" }
}

private fun Booking.Pending.resolve(reply: Reply): Booking.Resolved {
    val step = reduce(Event.Received(attempt, reply))
    val resolved = Booking.Resolved(attempt.command, reply)
    check(step == Transition(resolved))
    resolved.ignores(Event.Retry)
    resolved.ignores(Event.Restored)
    resolved.ignores(Event.LostReply(attempt))
    resolved.ignores(Event.Received(attempt, Reply.Booked("unexpected")))
    return resolved
}

private fun lostConfirmation() {
    val first = begin(alex)
    first.ignores(Event.Submit(alex))
    first.ignores(Event.Retry)
    val lost = first.reduce(Event.LostReply(first.attempt))
    check(lost == Transition(Booking.Unknown(first.attempt)))
    lost.state.ignores(Event.Submit(alex.copy(key = "new-key")))

    // The test supplies replies. The database is outside this reducer.
    val conflict = begin(sam).resolve(Reply.SlotTaken)
    check(conflict.reply.status == 409)

    // Reconstruct the persisted values as if the app had restarted.
    val saved = Booking.Unknown(Attempt(Command("Alex", "tue-1800", "a1"), 1))
    check(saved == lost.state)
    val restored = saved.reduce(Event.Restored)
    check(restored == Transition(saved))
    val retry = restored.state.reduce(Event.Retry)
    val second = Booking.Pending(Attempt(alex, 2))
    check(retry == Transition(second, second.attempt))

    second.ignores(Event.LostReply(first.attempt))
    second.ignores(Event.Received(first.attempt, Reply.SlotTaken))
    second.ignores(Event.Received(Attempt(sam, 2), Reply.SlotTaken))
    val result = second.resolve(Reply.Booked("b1"))
    check(result.reply.status == 201 && result.reply == Reply.Booked("b1"))
    println("PASS  Lost confirmation, Sam 409, Alex replay 201 b1, stale callbacks ignored")
}

private fun interruptedAttempt() {
    val pending = begin(alex)
    val restored = pending.reduce(Event.Restored)
    check(restored == Transition(Booking.Unknown(pending.attempt)))
    val retry = restored.state.reduce(Event.Retry)
    check(retry.sendAfterSave == Attempt(alex, 2))

    // A reply that arrives before a retry still identifies the current attempt.
    val slow = pending.reduce(Event.LostReply(pending.attempt)).state
    val booked = Reply.Booked("b1")
    check(slow.reduce(Event.Received(pending.attempt, booked)) == Transition(Booking.Resolved(alex, booked)))
    println("PASS  Interrupted attempt and late confirmation")
}

private fun changedPayload() {
    val changed = alex.copy(slot = "wed-1800")
    val rejected = begin(changed).resolve(Reply.KeyReused)
    check(rejected.reply.status == 422)
    rejected.ignores(Event.Submit(changed))
    println("PASS  Changed payload with the same key is terminal")
}

fun main() {
    lostConfirmation()
    interruptedAttempt()
    changedPayload()
}
