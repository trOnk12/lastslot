# Decision 001 · A timeout means the outcome is unknown

This optional worked example is on the reference branch. For the independent exercise, [start with the brief](https://github.com/trOnk12/lastslot/tree/from-scratch).

**Status** — The Kotlin reducer, SQL function and browser lab demonstrate parts of this decision separately. The HTTP flow below is the target for [issue 3](https://github.com/trOnk12/lastslot/issues/3).

A tutor can teach one person at a time. Alex and Sam both see an available slot. Even a perfectly up-to-date availability check can go stale between reading the schedule and tapping Book.

## The failure to reproduce

```mermaid
sequenceDiagram
    participant A as Alex's phone
    participant S as Booking API
    participant P as PostgreSQL
    participant B as Sam's client
    A->>A: Save the intent with key a1
    A->>S: Book Tuesday with a1
    S->>P: Reserve slot and store receipt
    P-->>S: Commit booking b1
    S--xA: Reply lost
    B->>S: Submit approved request s1
    S->>P: Reserve the same slot
    P-->>S: Store conflict
    S-->>B: 409 SLOT_TAKEN
    A->>S: Retry Tuesday with a1
    S->>P: Look up original command
    P-->>S: Return receipt b1
    S-->>A: 201 with b1
```

**Control case.** Roll back the first transaction, then let Sam submit. This time Sam wins. Alex sees the same missing reply as before, but retrying with the original key now yields a genuine conflict. The phone cannot distinguish these histories without hearing from the service.

## Four identities worth keeping apart

| Value | Lifetime | Reason |
| --- | --- | --- |
| Actor | Authenticated account, with a workspace once tenants exist | A queued command must never move to the next signed-in user. |
| Idempotency key | One intentional booking, across all retries | The service can return its original result even when a reply disappears. |
| Attempt | One delivery attempt on the device | Ignore an old callback after a new attempt starts. |
| Booking ID | One accepted booking | Display and reconcile the same business record. |

See [the retry identity exercise](https://pachulski.dev/course/system-design/04-retry-identity) and [PostgreSQL transaction isolation](https://www.postgresql.org/docs/17/transaction-iso.html). The examples use short keys. A real client should generate an opaque ID for each new intent and persist it before sending. The example label `b1` represents an opaque booking ID. PostgreSQL generates a numeric ID, which can have gaps even when only one row exists.

## Proposed HTTP contract

```http
POST /bookings HTTP/1.1
Content-Type: application/json
Idempotency-Key: a1

{"slot":"tue-1800"}
```

The service derives the actor from the authenticated session. The body cannot select it. For the experiment, the slot is the entire meaningful payload. If a duration or location becomes significant, include it in the canonical comparison and version the contract.

| Condition | Response | Client action |
| --- | --- | --- |
| New accepted command or exact replay of it | 201 with the original booking ID | Save the receipt and reconcile current status. |
| Slot unavailable for this command | 409 SLOT_TAKEN | Stop retries. Check existing bookings before offering alternatives. |
| Same actor and key with a different payload | 422 KEY_REUSED | Preserve the original outcome. Investigate the changed command. |
| No reply or ambiguous transport failure | Unknown | Keep the intent. Retry with the same key under the same identity within the retry policy. |

## Why two tables?

[The SQL function](../database/reserve.sql) first claims the actor and key. A simultaneous retry waits for the first transaction to finish. Only a new command competes for the unique slot. Both the reservation and its result become visible together. The test deliberately runs at READ COMMITTED and reads the saved result in a separate statement after any wait.

| Tempting shortcut | Counterexample |
| --- | --- |
| Disable the button after a tap | Sam has another device. |
| Check availability before the insert | Both transactions can read “free” before either writes. |
| Give every retry a fresh key | Alex loses the ability to distinguish an earlier success from a competitor’s win. |
| Store the receipt in process memory | A restart or another service replica loses it. |
| Let the model say “booked” after a proposal | Availability may change before a user approves the slot. |

## Next design decisions

The prototype has one fixed slot and keeps receipts indefinitely. Before adding cancellation, separate the original command outcome from the current status. Before deleting receipts, define a maximum replay window and a reconciliation path for older pending work. Before adding a message broker, reproduce a failure that requires independent delivery or replay. Record the decision, rejected alternatives and evidence in the next design note.
