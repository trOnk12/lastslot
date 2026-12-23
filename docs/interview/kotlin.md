# Kotlin problems from LastSlot

[Daily plan](../../ROADMAP.md#choose-a-week) · [Scorecard](README.md#scorecard) · [Android cases](android.md)

Open the card linked from today’s project checklist. Start in a blank document and write a compilable Kotlin/JVM function or small class. After the timer, take one useful input or check into the same LastSlot change. Keep simulations and comparison algorithms in tests if useful. A database constraint or a platform scheduler still needs its own integration test. Define the types and contract yourself. [Review growth rates](https://algs4.cs.princeton.edu/14analysis/) if needed. Use zero-based indices, exact case-sensitive IDs and valid inputs unless a prompt says otherwise. Assume up to 100,000 records unless the prompt or follow-up overrides that limit. Treat language features and library calls as part of your complexity argument. Explain one fact that remains true after each step and why that proves your result.

Open each folded section only after your first attempt. Save discussion extensions for review time if needed. Trace the check by hand, try the change, then freeze the text before compiling. If the check contradicts your answer, keep the smallest failing input. [Kotlin setup](https://kotlinlang.org/docs/command-line.html) · [Kotlin for programming contests](https://kotlinlang.org/docs/competitive-programming.html)

## K01

[Return to day 001](../weeks/01-backend.md#week-01)

**Did the retry change the booking?** Alex tapped Book and got no reply. A test harness recorded an ordered list of attempts from two independent users. Treat Tue 18 as the first slot and Wed 18 as a different synthetic ID. Each has an actor, a request key and a slot ID. In this single-workspace exercise, the same actor may repeat a key for the same slot. A different actor may independently use that key. Flag a key that one actor uses for two different slots.

Return the first conflicting pair of indices `i < j`, or no pair. Choose the smallest `j`, then the smallest `i`. Leave the input unchanged. Start with a simple approach and explain its cost. What would change if you received 100,000 attempts one at a time?

**On your phone**, read the four rows aloud. Which two rows, if any, conflict? What can you tell about the booking itself from attempts alone?

| Index | Actor | Key | Slot |
| --- | --- | --- | --- |
| 0 | Alex | a1 | Tue 18 |
| 1 | Sam | a1 | Tue 18 |
| 2 | Alex | a1 | Tue 18 |
| 3 | Alex | a1 | Wed 18 |

<details>
<summary>Check, change and reading</summary>

The four rows give `(0,3)`. The first three give no conflict. Try an empty log, then change the key on row 3. Distinguish a changed payload from a new intent. This example examines attempts only. It cannot prove who won. Use Alex’s rows 0 and 2 for the lost-reply test. Row 1 is Sam’s independent attempt. Try changing only Sam’s slot and check that it cannot conflict with Alex’s key. Row 3 is a separate negative case. On day 008, replay it after Alex has a stored receipt and compare it with a new key for an unknown slot.

**Optional transfer question** — Two lesson credits must add up to a target. Use the same rule for choosing distinct indices. For positive 32-bit inputs `[30,20,40,30]` and target 60, expect `(1,2)`. Try `[30]`, repeated values and overflow. Which part of your first approach still applies? Keep this variant for a later retry.

[MIT on hashing](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec4/) · [Kotlin maps](https://kotlinlang.org/docs/map-operations.html) · [Numeric types](https://kotlinlang.org/docs/numbers.html)
</details>

## K02

[Return to day 003](../weeks/01-backend.md#week-01)

**Distinct attempts.** Given a delivery log, find the longest contiguous run without a repeated (actor, key) pair. A repeated pair still counts as a repeat if its slot changes. Return its start and length, preferring the earliest start. The empty history returns `(0,0)`.

<details>
<summary>Check, change and reading</summary>

Let A, B, C and D stand for distinct pairs. Use (Alex, a1) and (Sam, a1) for A and B. `A B B A` returns `(0,2)`. `A B C A D` returns `(1,4)`. Show why a repeat outside the current run must be treated carefully. Change the limit to two occurrences per pair. Later compare the distinct-command race with the replay race. A repeated delivery alone does not establish a duplicate booking.

[USACO Guide on moving windows](https://usaco.guide/silver/two-pointers) · [Kotlin equality](https://kotlinlang.org/docs/equality.html)
</details>

## K03

[Return to day 006](../weeks/01-backend.md#week-02)

**How many calls started?** Your disposable race client records an integer start tick per HTTP call using a single clock. Given these ticks in ascending order with duplicates, count entries in `[start,end)`. Assume `start ≤ end`. One immutable array serves 100,000 queries, each expected to take logarithmic time.

<details>
<summary>Check, change and reading</summary>

`[5,5,7,9]` queried for `[5,7)` returns 2. Try `[5,5)`, an empty array and a range after the final timestamp. Change the upper boundary to inclusive when it can equal the largest integer. Explain every termination condition.

[Kotlin binary search and duplicate caveats](https://kotlinlang.org/docs/list-operations.html)
</details>

## K04

[Return to day 008](../weeks/01-backend.md#week-02)

**Did the requests overlap?** A single test coordinator measures a batch of calls on one monotonic clock. For unordered request intervals with integer ticks `start < end`, return the peak number of calls in flight and its earliest tick. The end tick is excluded. Empty input has peak zero and no tick. Identical intervals count separately.

<details>
<summary>Check, change and reading</summary>

`[9,10), [10,11)` gives `(1,9)`. Two copies of `[9,10)` give `(2,9)`. Try a nested interval. What changes if a retry occupies a client permit for five extra ticks? What can you infer about overlap inside PostgreSQL from overlapping client calls?

[MIT on sorting](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec3/) · [Kotlin ordering](https://kotlinlang.org/docs/collection-ordering.html)
</details>

## K05

[Return to day 011](../weeks/01-backend.md#week-03)

**Trace validator.** The synchronous part of a booking transaction emits nested events on one execution path. Its trace contains only `start(id)` and `end(id)`. Each end must match the most recently started unfinished operation. IDs can repeat. Return the first invalid end index, the input size if operations remain open at the end, or no error.

<details>
<summary>Check, change and reading</summary>

`+A +B -A -B` fails at 2. `+A +A -A` fails at 3. Empty input is valid. Now operations interleave on two independent threads. Which ordering rule survives? Explain why arbitrary asynchronous spans need a different check.

[Princeton on stacks and queues](https://algs4.cs.princeton.edu/13stacks/) · [Kotlin ArrayDeque](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-array-deque/)
</details>

## K06

[Return to day 013](../weeks/01-backend.md#week-03)

**Rebuild a fault timeline.** A test harness captured two streams of events, one from the proxy and one from the test client, on a single clock. Merge two disjoint acyclic singly linked lists sorted by ascending tick. Reuse the nodes. Preserve order within each source and put left-source nodes first on ties. Use constant extra space and define the empty result.

<details>
<summary>Check, change and reading</summary>

`L1 → L3a → L3b` with `R1 → R2` produces `L1, R1, R2, L3a, L3b`. Verify every original node appears exactly once and the tail terminates. Explain why a deterministic order for ties cannot prove which event caused the other. What if the inputs can share their final nodes? Give a failing case for the original assumptions.

[MIT on sequences and linked structures](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec2/) · [LastSlot history ordering](https://pachulski.dev/course/system-design/05-history)
</details>

## K07

[Return to day 026](../weeks/02-android.md#week-06)

**Pending retries.** Build a small in-memory model of due order under a fixed signed-in account. Compare only the choice of the next eligible item with Room. Removing an item in this model cannot simulate a durable lease or recovery. Each ID denotes one command. Implement `schedule(id, due)` and `poll(now)`. Scheduling replaces the current deadline for that ID. A poll removes and returns one due ID, preferring the earliest deadline then alphabetically smallest ID. Return no item if none is due. Times are nonnegative Long values. Avoid scanning every live item on each poll.

<details>
<summary>Check, change and reading</summary>

Schedule `A@10, A@30, B@20`. Polls at 25, 25 and 30 must give B, nothing and A. Schedule one ID a million times without polling. Explain live versus allocated space, worst-case versus amortised time and how you would cap memory.

[Pending work on pachulski.dev](https://pachulski.dev/course/jvm/chapter-choose-a-data-structure-for-pending-work) · [MIT heaps](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec8/) · [PriorityQueue costs](https://developer.android.com/reference/java/util/PriorityQueue)
</details>

## K08

[Return to day 016](../weeks/01-backend.md#week-04)

**Next opening.** A test fixture holds one tutor’s distinct start instants as integer minutes from a fixed origin. Given its binary search tree root, return the smallest minute greater than or equal to an arrival time, or no opening. Do not flatten the tree. Give bounds in terms of both height and node count.

<details>
<summary>Check, change and reading</summary>

For a root of 12 with children 8 and 18, arrivals 9, 12 and 19 give 12, 12 and no result. Draw the tree after inserting 30, 10 and 20 into an empty AVL tree. Explain what balancing preserves and how you would test it.

[MIT search trees](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec6/) · [AVL rotations](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec7/)
</details>

## K09

[Return to day 023](../weeks/02-android.md#week-05)

**Which controls can the user reach?** A synthetic snapshot of the booking screen forms an ordered tree. Each node has any number of children and a nonnegative integer count of actions attached directly to that node. Sum action counts at each depth from the root down. A missing root yields an empty list. Handle a chain of 100,000 nodes. What would this check miss about the spoken output?

<details>
<summary>Check, change and reading</summary>

Root 3 has children 5 and 7. The first child has a child with count 2. Expect `[3,12,2]`. Compare a chain with a wide tree. What if an imported child can appear under two different parents and should count once at its shallowest depth?

[MIT breadth-first search](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec9/) · [Kotlin ArrayDeque](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-array-deque/)
</details>

## K10

[Return to day 018](../weeks/01-backend.md#week-04)

**Check a catalogue fixture.** A test generator creates tutor handles under shared prefixes. Check the distinct counts before using the data to test row identity. Insert nonempty lower-case ASCII handles, ignoring duplicate inserts. Return the number of distinct handles with a supplied prefix, including a handle equal to that prefix. An empty prefix matches all. Plan for 100,000 queries and at most one million inserted characters in total. Query time should depend on prefix length.

<details>
<summary>Check, change and reading</summary>

Insert `an, anna, amy, an`. For `an`, `ann`, the empty prefix and `x` expect 2, 1, 3 and 0. Now support removing a handle. Test removing `an` twice while preserving `anna`. Discuss storage per node.

[Princeton on tries and prefix queries](https://algs4.cs.princeton.edu/52trie/)
</details>

## K11

[Return to day 021](../weeks/02-android.md#week-05)

**Reproduce a recovery bug.** Each vertex is a complete synthetic client state. A directed edge represents one allowed test action. Given a start and target, return the fewest actions needed to reproduce the target or report that it is unreachable. The endpoints exist. Self-loops, repeated edges, cycles and isolated states are valid. Bound the total number of edges at 200,000.

<details>
<summary>Check, change and reading</summary>

`A→B, B→A, A→C, C→D` gives two actions from A to D. Try A = saved, B = observer detached, C = sent, D = reply missing. Explain which extra server state a device trace cannot establish. D to A is impossible. A to A takes zero. Now return one shortest path and explain how you chose between equally short paths.

[MIT on shortest paths by edge count](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec9/) · [Princeton directed graphs](https://algs4.cs.princeton.edu/42digraph/)
</details>

## K12

[Return to day 031](../weeks/02-android.md#week-07)

**Blocked sync.** A test harness schedules history refreshes, appends and assertions. Given job IDs and directed pairs `(prerequisite, dependent)`, return any valid execution order for every job or report that none exists. Include isolated jobs. Pairs are distinct. Avoid assuming that a 100,000-deep dependency chain fits the call stack.

<details>
<summary>Check, change and reading</summary>

For `A→C, B→C` plus isolated D, validate every ID and the relative positions rather than comparing one fixed sequence. Add `C→A`. Now name an actual cycle. Is every job left blocked necessarily on that cycle?

[MIT depth-first search](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec10/) · [Princeton cycle detection and ordering](https://algs4.cs.princeton.edu/42digraph/)
</details>

## K13

[Return to day 028](../weeks/02-android.md#week-06)

**Time to recovery.** Build a weighted variant of the [K11 recovery graph](#k11). Start at A, waiting after a timeout, and aim for D, eligible to retry. Let B be a connectivity check. Give each edge a fixed delay of 0 to one billion milliseconds, including any required backoff. Find the minimum elapsed time to reach the target in that model. A shortest test path is a prediction, never authority to bypass a retry policy. Include parallel edges, unreachable nodes and a route whose total exceeds a signed 32-bit integer.

<details>
<summary>Check, change and reading</summary>

`A→D 9, A→B 2, B→D 3, B→A 0` costs 5 from A to D. Explain why seeing the target for the first time is insufficient. For a discussion extension, suppose you can compute a lower bound on the remaining mandatory delay. Compare Dijkstra and A* and state the assumptions behind early stopping.

[MIT Dijkstra](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec13/) · [Interactive pathfinding and A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html)
</details>

## K14

[Return to day 033](../weeks/02-android.md#week-07)

**A test budget.** All mandatory checks for the offline history release already have reserved time. You have up to 100 independent optional test scenarios. Each has a positive integer cost in seconds and a positive integer value up to 10,000. Values add and each scenario can be chosen once. Return the maximum total value within a remaining integer budget of 0 to 10,000 seconds.

<details>
<summary>Check, change and reading</summary>

For `(seconds,value)` of `(2,4), (3,5), (4,7)` and budget 5, expect 9. A lone `(2,4)` with budget 4 scores 4. Explain what state you must remember. What if the budget has 50 bits but the small bound on value still holds? Which quantity could now be cheaper to track?

**Discussion extension** — Lift the exercise bounds. Compare general 0/1 knapsack with binary-encoded durations, values and capacity to a shortest tour through every centre with binary-encoded integer costs. Formulate each as a yes/no question with a threshold. Explain what a verifier checks, what NP-complete means and why the numeric size of the budget matters.

[MIT on pseudopolynomial time](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec18_pdf/) · [MIT on decision problems and complexity](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec19/) · [Princeton on intractability](https://algs4.cs.princeton.edu/66intractability/)
</details>

[Back to the daily plan](../../ROADMAP.md#choose-a-week)
