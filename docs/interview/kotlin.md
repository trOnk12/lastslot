# Kotlin problem sessions

[Seven-week timetable](README.md) · [Scorecard](README.md#scorecard) · [Android cases](android.md)

Write a compilable Kotlin/JVM function or small class from a blank document. Define the types and contract yourself. [Review growth rates](https://algs4.cs.princeton.edu/14analysis/) if needed. Use zero-based indices, exact case-sensitive IDs and valid inputs unless a prompt says otherwise. Assume up to 100,000 records unless the prompt or follow-up overrides that limit. Treat language features and library calls as part of your complexity argument. Explain one fact that remains true after each step and why that proves your result.

Open each folded section only after your first attempt. Save discussion extensions for review time if needed. Trace the check by hand, try the change, then freeze the text before compiling. If the check contradicts your answer, keep the smallest failing input. [Kotlin setup](https://kotlinlang.org/docs/command-line.html) · [Kotlin for programming contests](https://kotlinlang.org/docs/competitive-programming.html)

## K01

**Fill an hour.** Given a list of positive lesson credits in minutes and a positive target, return two distinct indices `i < j` whose values sum to the target, or no pair. Choose the smallest `j`, then the smallest `i`. All inputs fit a signed 32-bit integer. Do not mutate the input.

On your phone, trace `[30, 20, 40, 30]` for target 60. Before coding, say why one 30 cannot be used twice. Give a simple approach first. How much work would it do on 100,000 credits if there is no pair?

<details>
<summary>Check, change and reading</summary>

For target 60, the example gives `(1,2)`, `[30]` gives no pair, `[30,30,30]` gives `(0,1)` and `[10,10,50]` gives `(0,2)`. Now credits arrive one at a time. When can you stop? Defend the memory cost and handle overflow.

[MIT on hashing](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec4/) · [Kotlin maps](https://kotlinlang.org/docs/map-operations.html) · [Numeric types](https://kotlinlang.org/docs/numbers.html)
</details>

## K02

**Consecutive tutors.** Given a history of tutor IDs, find the longest contiguous run with no repeated ID. Return its start and length, preferring the earliest start. The empty history returns `(0,0)`.

<details>
<summary>Check, change and reading</summary>

`A B B A` returns `(0,2)`. `A B C A D` returns `(1,4)`. Show why a repeat outside the current run must be treated carefully. Change the limit to two occurrences per ID.

[USACO Guide on moving windows](https://usaco.guide/silver/two-pointers) · [Kotlin equality](https://kotlinlang.org/docs/equality.html)
</details>

## K03

**Quiet hours.** In an ascending array of integer timestamps with duplicates, count entries in `[start,end)`. Assume `start ≤ end`. One immutable array serves 100,000 queries, each expected to take logarithmic time.

<details>
<summary>Check, change and reading</summary>

`[5,5,7,9]` queried for `[5,7)` returns 2. Try `[5,5)`, an empty array and a range after the final timestamp. Change the upper boundary to inclusive when it can equal the largest integer. Explain every termination condition.

[Kotlin binary search and duplicate caveats](https://kotlinlang.org/docs/list-operations.html)
</details>

## K04

**Room capacity.** For unordered lesson intervals with integer minutes `start < end`, return peak simultaneous attendance and its earliest minute. An end minute is excluded. Empty input has peak zero and no minute. Identical bookings count separately.

<details>
<summary>Check, change and reading</summary>

`[9,10), [10,11)` gives `(1,9)`. Two copies of `[9,10)` give `(2,9)`. Try a nested interval. What changes if every room must stay blocked for five minutes after the lesson?

[MIT on sorting](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec3/) · [Kotlin ordering](https://kotlinlang.org/docs/collection-ordering.html)
</details>

## K05

**Trace validator.** A trace contains only `start(id)` and `end(id)`. Each end must match the most recently started unfinished operation. IDs can repeat. Return the first invalid end index, the input size if operations remain open at the end, or no error.

<details>
<summary>Check, change and reading</summary>

`+A +B -A -B` fails at 2. `+A +A -A` fails at 3. Empty input is valid. Now operations interleave on two independent threads. Which ordering rule survives?

[Princeton on stacks and queues](https://algs4.cs.princeton.edu/13stacks/) · [Kotlin ArrayDeque](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-array-deque/)
</details>

## K06

**Join local histories.** Merge two disjoint acyclic singly linked lists sorted by ascending minute. Reuse the nodes. Preserve order within each source and put left-source nodes first on ties. Use constant extra space and define the empty result.

<details>
<summary>Check, change and reading</summary>

`L1 → L3a → L3b` with `R1 → R2` produces `L1, R1, R2, L3a, L3b`. Verify every original node appears exactly once and the tail terminates. What if the inputs can share their final nodes? Give a failing case for the original assumptions.

[MIT on sequences and linked structures](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec2/) · [LastSlot history ordering](https://pachulski.dev/course/system-design/05-history)
</details>

## K07

**Pending retries.** Implement `schedule(id, due)` and `poll(now)`. Scheduling replaces the current deadline for that ID. A poll removes and returns one due ID, preferring the earliest deadline then alphabetically smallest ID. Return no item if none is due. Times are nonnegative Long values. Avoid scanning every live item on each poll.

<details>
<summary>Check, change and reading</summary>

Schedule `A@10, A@30, B@20`. Polls at 25, 25 and 30 must give B, nothing and A. Schedule one ID a million times without polling. Explain live versus allocated space, worst-case versus amortised time and how you would cap memory.

[Pending work on pachulski.dev](https://pachulski.dev/course/jvm/chapter-choose-a-data-structure-for-pending-work) · [MIT heaps](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec8/) · [PriorityQueue costs](https://developer.android.com/reference/java/util/PriorityQueue)
</details>

## K08

**Next opening.** Given the root of a binary search tree of distinct integer start minutes, return the smallest minute greater than or equal to an arrival time, or no opening. Do not flatten the tree. Give bounds in terms of both height and node count.

<details>
<summary>Check, change and reading</summary>

For a root of 12 with children 8 and 18, arrivals 9, 12 and 19 give 12, 12 and no result. Draw the tree after inserting 30, 10 and 20 into an empty AVL tree. Explain what balancing preserves and how you would test it.

[MIT search trees](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec6/) · [AVL rotations](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec7/)
</details>

## K09

**Department coverage.** Each node in an ordered tree has any number of children and a nonnegative integer booking count of its own. Return the sum at each depth from the root down. A missing root yields an empty list. Handle a chain of 100,000 departments.

<details>
<summary>Check, change and reading</summary>

Root 3 has children 5 and 7. The first child has a child with count 2. Expect `[3,12,2]`. Compare a chain with a wide tree. What if an imported child can appear under two different parents and should count once at its shallowest depth?

[MIT breadth-first search](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec9/) · [Kotlin ArrayDeque](https://kotlinlang.org/api/core/kotlin-stdlib/kotlin.collections/-array-deque/)
</details>

## K10

**Tutor lookup.** Insert nonempty lower-case ASCII handles, ignoring duplicate inserts. Return the number of distinct handles with a supplied prefix, including a handle equal to that prefix. An empty prefix matches all. Plan for 100,000 queries and at most one million inserted characters in total. Query time should depend on prefix length.

<details>
<summary>Check, change and reading</summary>

Insert `an, anna, amy, an`. For `an`, `ann`, the empty prefix and `x` expect 2, 1, 3 and 0. Now support removing a handle. Test removing `an` twice while preserving `anna`. Discuss storage per node.

[Princeton on tries and prefix queries](https://algs4.cs.princeton.edu/52trie/)
</details>

## K11

**Transfer a reservation.** A directed edge allows one transfer between centres. Given a start and target, return the fewest transfers or no route. The endpoints exist. Self-loops, repeated edges, cycles and isolated centres are valid. Bound the total number of edges at 200,000.

<details>
<summary>Check, change and reading</summary>

`A→B, B→A, A→C, C→D` gives two transfers from A to D. D to A is impossible. A to A takes zero. Now return one shortest path and explain how you chose between equally short paths.

[MIT on shortest paths by edge count](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec9/) · [Princeton directed graphs](https://algs4.cs.princeton.edu/42digraph/)
</details>

## K12

**Blocked sync.** Given job IDs and directed pairs `(prerequisite, dependent)`, return any valid execution order for every job or report that none exists. Include isolated jobs. Pairs are distinct. Avoid assuming that a 100,000-deep dependency chain fits the call stack.

<details>
<summary>Check, change and reading</summary>

For `A→C, B→C` plus isolated D, validate every ID and the relative positions rather than comparing one fixed sequence. Add `C→A`. Now name an actual cycle. Is every job left blocked necessarily on that cycle?

[MIT depth-first search](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec10/) · [Princeton cycle detection and ordering](https://algs4.cs.princeton.edu/42digraph/)
</details>

## K13

**Travel time.** Use K11's directed network. Each edge now costs 0 to one billion minutes. Return the minimum total cost rather than the fewest transfers. Include parallel edges, unreachable nodes and a route whose total exceeds a signed 32-bit integer.

<details>
<summary>Check, change and reading</summary>

`A→D 9, A→B 2, B→D 3, B→A 0` costs 5 from A to D. Explain why seeing the target for the first time is insufficient. For a discussion extension, suppose you have a lower bound on remaining map distance, converted to a valid lower bound on travel time. Compare Dijkstra and A* and state the assumptions behind early stopping.

[MIT Dijkstra](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec13/) · [Interactive pathfinding and A*](https://www.redblobgames.com/pathfinding/a-star/introduction.html)
</details>

## K14

**A tutor's preparation budget.** You have up to 100 independent tasks. Select any subset. Each task has a positive integer duration and a positive value up to 10,000. Each is available once. Return maximum total value within an integer budget of 0 to 10,000 minutes.

<details>
<summary>Check, change and reading</summary>

For `(minutes,value)` of `(2,4), (3,5), (4,7)` and budget 5, expect 9. A lone `(2,4)` with budget 4 scores 4. Explain what state you must remember. What if the budget has 50 bits but the small bound on value still holds? Which quantity could now be cheaper to track?

**Discussion extension** — Lift the exercise bounds. Compare general 0/1 knapsack with binary-encoded durations, values and capacity to a shortest tour through every centre with binary-encoded integer costs. Formulate each as a yes/no question with a threshold. Explain what a verifier checks, what NP-complete means and why the numeric size of the budget matters.

[MIT on pseudopolynomial time](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec18_pdf/) · [MIT on decision problems and complexity](https://ocw.mit.edu/courses/6-006-introduction-to-algorithms-spring-2020/resources/mit6_006s20_lec19/) · [Princeton on intractability](https://algs4.cs.princeton.edu/66intractability/)
</details>

[Return to the timetable](README.md)
