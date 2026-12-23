# 21–24 · Find and recover a failure

[Roadmap](../../ROADMAP.md) · [Previous block](05-ai.md) · [Assessments](../assessments.md)

Use the versioned service, an Android client, the worker and the fake notification sink. All drills use isolated synthetic data. Label the environment and separate observed results from targets.

## Week 21

### How can every server graph be green while Alex is still waiting?

**Predict.** The app has been offline for ten minutes. Which part of the system can observe the age of its unresolved booking right now?

**First hour this week** · [K05](../interview/kotlin.md#k05) · Compare the synchronous transaction trace with the client, server and worker traces. Identify a wait no server span can see and verify it on a disconnected device. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 101** · Define recovery time from Alex’s perspective and write down which intervals the server cannot see.
- [ ] **Day 102** · Instrument the app and service, link separate attempts and inspect one JDBC span. Remove sensitive fields.
- [ ] **Day 103** · Connect worker delivery to the trace. Track unresolved work separately from completed requests.
- [ ] **Day 104** · Build one dashboard and seed a stall. Trigger an alert, follow the runbook and verify recovery.
- [ ] **Day 105** · Repeat with a disconnected phone and no server errors. Show the difference in observable evidence.

**Start here.** Read [what a trace represents](https://pachulski.dev/course/perf/01-what-a-trace-is) and [which users felt the slowdown](https://pachulski.dev/course/backend-ops/15-signals). Sketch two attempts for one intention and one worker delivery. Give them distinct attempt identifiers.

**Build.** Follow the OpenTelemetry examples for [Android](https://opentelemetry.io/docs/platforms/client-apps/android/) and [Spring Boot](https://opentelemetry.io/docs/languages/java/getting-started/). Verify [JDBC coverage](https://opentelemetry.io/docs/zero-code/java/agent/supported-libraries/) in your chosen setup. Use [context propagation](https://opentelemetry.io/docs/concepts/context-propagation/) within a request and [span links](https://opentelemetry.io/docs/concepts/signals/traces/) across separate attempts or later delivery. A trace ID cannot replace the booking key.

Use [metric design guidance](https://prometheus.io/docs/practices/instrumentation/) and [a first Grafana dashboard](https://grafana.com/docs/grafana/latest/fundamentals/getting-started/first-dashboards/) for unresolved count, age of the oldest queued event, recovery duration and completed outcomes. Keep high-cardinality IDs out of metric labels. Follow [sensitive-data handling](https://opentelemetry.io/docs/security/handling-sensitive-data/). Track pending age on the phone and report on reconnection. An online synthetic probe can detect a broken flow while real disconnected devices are silent.

**Pass when** you can reconstruct a lost reply and worker retry using redacted evidence. Trigger an alert with a seeded stall. Include outstanding work alongside latency for completed work. Explain why a disconnected phone cannot tell the server it is stuck. Write an [incident runbook](https://sre.google/workbook/incident-response/) and justify [the alert threshold](https://sre.google/workbook/alerting-on-slos/).

**Agent review.** Give an agent a partial trace without the database span. Ask what it can prove and what it needs to inspect next.

## Week 22

### Are fast failures hiding slow bookings?

**Predict.** Run 1,000 requests against a slot that was already taken. What does the resulting p95 say about successful bookings?

**First hour this week** · [K04](../interview/kotlin.md#k04) · Repeat the client overlap exercise under bounded load. Compare peak concurrency with pool waits, correct results and failed requests. Defend the limits of the measurement. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 106** · Prepare fresh fixtures and a bounded workload with explicit correctness assertions and abort conditions.
- [ ] **Day 107** · Measure independent slots, simultaneous same-key requests and contention for one fresh slot.
- [ ] **Day 108** · Separate successful and rejected requests. Inspect SQL plans, pool delays, lock waits and dropped work.
- [ ] **Day 109** · Change one variable. Repeat the workload three times and save all observations, including slower results.
- [ ] **Day 110** · Present a capacity recommendation with uncertainties, costs and one reason a faster result could mislead.

**Start here.** Work through [queue wait versus slow SQL](https://pachulski.dev/course/system-design/12-diagnosis). Read [k6’s first test](https://grafana.com/docs/k6/latest/get-started/running-k6/) and [checks](https://grafana.com/docs/k6/latest/using-k6/checks/). Keep each round independent with fresh slots, commands and an explicit request budget.

**Build.** Run each workload three times after warm-up. Keep hardware, dataset size and offered traffic visible. Compare [per-scenario thresholds](https://grafana.com/docs/k6/latest/using-k6/thresholds/), [expected status codes](https://grafana.com/docs/k6/latest/javascript-api/k6-http/set-response-callback/) and [dropped iterations](https://grafana.com/docs/k6/latest/using-k6/scenarios/concepts/dropped-iterations/). Report missing or failed requests. Configure 409 as expected only where contention is intentional.

| Complete round of N requests | Responses | Additional bookings |
| --- | --- | ---: |
| N independent intents for one open slot | One 201 and N−1 conflicts | 1 |
| N retries of one intent on one open slot | N successes with one ID | 1 |
| N independent intents for N open slots | N successes with distinct IDs | N |

**Pass when** body assertions and independent SQL counts agree. Report p95 by outcome, throughput, failures and sample size. Compare [pool metrics](https://docs.spring.io/spring-boot/reference/actuator/metrics.html), [lock waits](https://www.postgresql.org/docs/17/monitoring-locks.html) and [query plans](https://www.postgresql.org/docs/17/using-explain.html). Change one variable, then repeat. Investigate incorrect outcomes before celebrating lower latency.

**Agent review.** Hand over only the aggregate graph. Ask for two plausible causes and collect the evidence needed to rule one out.

## Week 23

### Did rolling the image back also recover missing data?

**Predict.** Booking A predates a backup. Booking B commits afterwards. A faulty release removes both. What does reverting the application recover?

**First hour this week** · [K03](../interview/kotlin.md#k03) · Place one synthetic write on each side of the backup boundary. Count the affected window, then compare exact IDs after restore. Challenge a recovery that preserves counts but substitutes an ID. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 111** · Set recovery targets. Recreate staging in isolation. Disable real delivery and verify the backup destination.
- [ ] **Day 112** · Seed booking A, take an encrypted backup and seed B. Identify how to distinguish the two in recovery.
- [ ] **Day 113** · Rehearse a binary rollback. Measure time to successful reads, writes and replay before changing any data.
- [ ] **Day 114** · Restore separately into blank storage. Reconcile IDs, outbox records and fake provider state before resuming.
- [ ] **Day 115** · Repeat one failed or slow step. Record observed recovery time, lost operations and any residual uncertainty.

**Start here.** Try [recovering the right history](https://pachulski.dev/course/system-design/13-recovery) and [canarying releases](https://sre.google/workbook/canarying-releases/). Review [service objectives](https://sre.google/workbook/implementing-slos/). Set two targets before the drill — maximum acceptable recovery time and maximum acceptable lost history.

**Build.** Use a [staging Compose override](https://docs.docker.com/compose/how-tos/production/) with separate storage. Run the drills independently.

1. Revert to a pinned previous image against the upgraded schema. Verify old and new receipts, the worker and a new booking.
2. Follow [pgBackRest’s guide](https://pgbackrest.org/user-guide.html), especially repository encryption and restore. Take a backup between marked bookings A and B. Keep recovery secrets separate. Restore into an empty isolated environment with outgoing delivery disabled. Compare IDs, request results and unacknowledged events. Document where B could be recovered from or declare it missing.
3. Reconcile the restored outbox against the durable fake provider before any delivery resumes. Replaying a receipt must not create another booking.

**Pass when** your log states actual recovery time, the last recoverable operation, unrecovered IDs and whether the targets held. Keep evidence of the original and restored states. Repeat after one improvement.

**Agent review.** Ask which unsafe assumption in the runbook would cause a duplicate send or a restore over the source. Fix the procedure and test it.

**Further work.** Provision a disposable environment using [Terraform’s local Docker tutorial](https://developer.hashicorp.com/terraform/tutorials/docker-get-started). Document creation and teardown. A local exercise carries no cloud deployment claim.

## Week 24

### Can someone use and operate this without you?

**Predict.** A learner asks, “The confirmation disappeared. Do I have to book again?” Which visible evidence will they trust?

**First hour this week** · [L5](../interview/leadership.md#l5) · Give someone the original missing-reply symptom. Measure whether they can recover the right booking using your runbook. If working alone, label the rehearsal and record one missing instruction. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 116** · Prepare a consent-based synthetic task. Ask a willing adult tutor to try it or run a labelled self-test.
- [ ] **Day 117** · Fix the most consequential observed problem. Retest a comparable task without prompting the answer.
- [ ] **Day 118** · Hand the build and one incident symptom to a reviewer. Capture missing steps or run a clean self-drill.
- [ ] **Day 119** · Correct the runbook and rerun recovery. Record a 90-second walkthrough and prepare reproducible release notes.
- [ ] **Day 120** · Run assessment 6. Defend two decisions without notes. Publish only verified outcomes and prioritise the next change.

**Start here.** Review [the end-to-end seating design](https://pachulski.dev/course/system-design/14-design-review), [moderated usability testing](https://www.gov.uk/service-manual/user-research/using-moderated-usability-testing) and [getting permission to observe](https://www.gov.uk/service-manual/user-research/getting-users-consent-for-research).

**Build.** Invite an adult tutor to use synthetic bookings if available. Give one neutral task and avoid coaching. Observe completion, assistance, mistaken conclusions and unnecessary steps. With permission, keep anonymised observations. Fix the highest-impact issue. Retest a comparable case using [the same measures](https://www.gov.uk/service-manual/measuring-success/usability-benchmarking-a-website-or-whole-service). A single participant and a repeated task both limit the claim.

Give a second engineer a tagged build and the symptom “booking confirmed, notification missing”. Ask them to follow the runbook from a clean checkout. Note every point where help was necessary. If working alone, reset the environment for a timed self-drill and clearly mark independent feedback as outstanding.

**Pass when** the [release notes](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository) link reproducible commands, measured results, a [sequence of operations](https://c4model.com/diagrams/dynamic), the before-and-after behaviour and unresolved risks. Name the environment, evidence type and any untested client. Review retention and permissions before considering real data.

**Agent review.** Let an agent challenge the strongest claim in the release notes. Replace unsupported claims with the exact observation. Keep your own final decision.

[Review the six assessments](../assessments.md) · [Return to the plan](../../ROADMAP.md)
