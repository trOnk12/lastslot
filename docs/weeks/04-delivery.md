# 13–16 · Identity, events and release safety

[Roadmap](../../ROADMAP.md) · [Previous block](03-kmp.md) · [Next block](05-ai.md)

Start with the paired clients and versioned bookings. Keep the system local while adding identity. A Spring module, a worker and a database are enough. Keep the synthetic notification provider disconnected from real recipients.

## Week 13

### Can an old key recover someone else’s receipt?

**Predict.** Alex leaves workspace A and signs into B. A replay still carries an old key. Which checks must run before any receipt can be returned?

**First hour this week** · [K01](../interview/kotlin.md#k01) · Two workspaces now use the same actor and key. Extend the original identity rule, then test access after revocation. A matching log entry alone cannot authorise a read. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 061** · Draw the trust boundaries. Design a role matrix with two workspaces and three synthetic users. Remove the runtime test-identity shortcut.
- [ ] **Day 062** · Start a local provider and complete one native sign-in. Verify the app and server use the same issuer.
- [ ] **Day 063** · Configure API validation and authorisation. Prove wrong issuer, audience and expired access are rejected.
- [ ] **Day 064** · Change workspace while offline and revoke membership during a retry. Test old receipt lookup and log hygiene.
- [ ] **Day 065** · Review failure results with a clean session. Document the compatibility boundary for old clients.

**Start here.** Work through [who vouched for the caller](https://pachulski.dev/course/backend-ops/10-session) and [delegated authority and recovery](https://pachulski.dev/course/security/chapter-accounts-delegated-authority-and-recovery). Explain the difference between signing into the client and authorising the API call. Review [the HTTPS handshake](https://pachulski.dev/course/security/08-tls-the-blocks-together) before configuring the client.

**Build.** Use [Keycloak locally](https://www.keycloak.org/getting-started/getting-started-docker), [AppAuth for Android](https://github.com/openid/AppAuth-Android/blob/master/README.md) and the [native-app flow in RFC 8252](https://www.rfc-editor.org/rfc/rfc8252.html). Use a browser, authorisation code and PKCE. Register exact redirect URIs. Check [issuer hostname configuration](https://www.keycloak.org/server/hostname) from both app and server. Retire the earlier test-only identity route from runtime builds. Follow [current OAuth security guidance](https://www.rfc-editor.org/rfc/rfc9700.html). Keep development credentials local and use synthetic accounts.

1. Configure [Spring’s resource server](https://docs.spring.io/spring-security/reference/servlet/oauth2/resource-server/jwt.html) to validate the access token, issuer, audience and expiry. An ID token is for the client. Map [issuer and subject](https://openid.net/specs/openid-connect-core-1_0.html#ClaimStability) to an internal account.
2. Apply [object-level authorisation](https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html) on every read, write and replay. Scope keys by workspace, actor and operation. Check current membership before returning an old result. Prevent queued work from switching workspaces.
3. Test the policy with [MockMvc](https://docs.spring.io/spring-security/reference/servlet/test/mockmvc/oauth2.html), then use a real provider and decoder for wrong issuer, audience and expired-token tests. Use [the logging checklist](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html) to inspect output.

**Pass when** the owner can recover a receipt. A second member, an outsider and a former member cannot retrieve it using the same key. Logout pauses queued work. A refreshed session belonging to someone else cannot inherit it. Preserve the request on temporary auth failure. Record the role matrix and redacted results.

**Agent review.** Give an agent a passing mocked-authentication test and ask what token checks it actually executed. Show the real decoder test that covers the gap.

## Week 14

### Can a notification be accepted twice?

**Predict.** A retry returns 201 again. What goes wrong if the HTTP controller creates an email event every time it sees that status?

**First hour this week** · [K07](../interview/kotlin.md#k07) · Reuse the replaced deadline and stale worker case for the outbox. Predict claims, provider calls and external effects separately, then compare them after a crash. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 066** · Enumerate booking state changes and assign event IDs. Prove a replay cannot create another notification.
- [ ] **Day 067** · Implement event persistence in the transaction and roll back between the writes. Compare database counts.
- [ ] **Day 068** · Build a worker with reclaimable delivery state and a durable fake provider. Make two workers contend.
- [ ] **Day 069** · Stop the worker after acceptance. Repeat inside and outside the provider’s deduplication window.
- [ ] **Day 070** · Reconcile request, event and acceptance records. Explain which duplicates are impossible and which remain possible.

**Start here.** Run [event 41 through both crash windows](https://pachulski.dev/course/system-design/07-outbox). Compare the failure to the [transactional outbox pattern](https://microservices.io/patterns/data/transactional-outbox.html). Draw the boundary around the booking mutation and event insert.

**Build.** Insert a stable event ID and aggregate version only when state changes, in the same transaction. Use [a scheduled worker](https://docs.spring.io/spring-framework/reference/integration/scheduling.html) and [short queue claims](https://www.postgresql.org/docs/17/sql-select.html#SQL-FOR-UPDATE-SHARE) with expiring leases. Commit the claim before external I/O. Use `SKIP LOCKED` only for queue distribution. Keep a durable fake provider whose deduplication records survive worker restart. Use [a real provider’s idempotency window](https://resend.com/docs/dashboard/emails/idempotency-keys) as a design example.

**Pass when** a committed creation and all its retries create one event. A rollback, rejected command or changed payload creates no new event. Stop the worker between provider acceptance and acknowledgement. Retry inside the deduplication window and observe two attempts, one acceptance. Repeat with deduplication disabled or expired. Document why acceptance says nothing about opening an email.

**Agent review.** Ask the agent to prove exactly-once delivery. Identify the external state it cannot control. Attach a trace demonstrating the limitation.

## Week 15

### Can a new consumer reconstruct yesterday’s schedule?

**Predict.** The delivery queue is empty. The projection database is also empty. Where could a new consumer find the missing history?

**First hour this week** · [K12](../interview/kotlin.md#k12) · Order a synthetic replay with a missing prerequisite. Distinguish an absent event from a cycle and show which unrelated bookings can still progress. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 071** · Define a versioned event envelope and write a Java consumer against captured fixtures.
- [ ] **Day 072** · Write an inbox and a projection in one transaction. Retry after a simulated crash before acknowledgement.
- [ ] **Day 073** · Feed duplicated, missing and out-of-order versions. Prove that unrelated bookings can still progress.
- [ ] **Day 074** · Quarantine an invalid message. Repair and replay it. Rebuild the projection from a clean snapshot or retained history.
- [ ] **Day 075** · Compare every resulting ID, version and state. Confirm notification side effects stayed disabled during rebuild.

**Start here.** Work through [rebuilding a concert seating map](https://pachulski.dev/course/system-design/chapter-rebuild-a-concert-seating-map-from-reservation-events). Compare [idempotent consumer storage](https://microservices.io/post/microservices/patterns/2020/10/16/idempotent-consumer.html) with [rebuilding projections](https://learn.microsoft.com/en-us/azure/architecture/patterns/event-sourcing). Keep the booking tables authoritative.

**Build.** Use a retained immutable event fixture or log. For pre-outbox bookings, start with a versioned snapshot at the cutover. Implement a Java handler with [typed records](https://dev.java/learn/language/oop/records/). Store an inbox entry keyed by consumer and event ID and update its projection atomically. Acknowledge only after commit. If version 3 arrives before 2, persist the gap and buffer the event. Never mark it successfully applied until incorporated.

**Pass when** delivery order `v1, v3, v3, restart, v2` converges to the same state as `v1, v2, v3`. A second booking progresses independently. An unreadable schema reaches quarantine after bounded attempts and can be replayed after repair. Rebuild into a fresh projection with its own inbox and notification side effects disabled. Compare IDs, versions and statuses against the authoritative rows.

**Agent review.** Have an agent generate a scrambled event sequence. Predict the projection by hand. Keep the smallest sequence that exposes a bug.

**Further work.** Try [Kafka consumer recovery](https://pachulski.dev/course/system-design/chapter-follow-a-record-through-apache-kafka) in [Testcontainers](https://java.testcontainers.org/modules/kafka/). Show what happens if SQL commits just before an offset update. Report what the broker buys over the original setup.

## Week 16

### Will yesterday’s app still work after today’s migration?

**Predict.** A release adds a required field. The new image boots but an old worker still processes yesterday’s events. What breaks first?

**First hour this week** · [L4](../interview/leadership.md#l4) · Explain to a release lead when you would stop a migration. Rehearse the rollback and revise your recommendation after an old client reads a new receipt. Follow the [five-day routine](../../ROADMAP.md#keep-the-first-hour-difficult).

**Five working days**

- [ ] **Day 076** · Package a pinned build and start API, database, identity provider and worker from clean configuration.
- [ ] **Day 077** · Build a repeatable check pipeline. Verify it rejects a deliberate defect with read-only permissions.
- [ ] **Day 078** · Upgrade from the previous release with a pending event and both successful and rejected receipts.
- [ ] **Day 079** · Revert the app binary against the expanded schema. Verify old reads, new writes and worker processing.
- [ ] **Day 080** · Run assessment 4. Publish upgrade and rollback instructions with an explicit compatibility window.

**Start here.** Compare [two releases sharing a schema](https://pachulski.dev/course/backend-ops/12-migrate) and [the rollback test that depended on a compiler](https://pachulski.dev/measured/007-rollback/). Use [parallel change](https://martinfowler.com/bliki/ParallelChange.html) to split expansion, migration and removal.

**Build.** Use [Spring Boot image packaging](https://docs.spring.io/spring-boot/gradle-plugin/packaging-oci-image.html), [image digests](https://pachulski.dev/course/docker/14-tags-move-digests-dont), [Compose profiles](https://docs.docker.com/compose/how-tos/profiles/) and [a local realm import](https://www.keycloak.org/server/containers). Run old and new builds against the expanded schema with migration validation enabled. Preserve a matching old client, a 201 and a 409 receipt, a queued event and a cancellation.

Set up [a GitHub Actions workflow](https://docs.github.com/en/actions/get-started/quickstart) with [Gradle checks](https://docs.github.com/en/actions/tutorials/build-and-test-code/java-with-gradle) and [pull request triggers](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows) on disposable GitHub-hosted runners for public contributions. Keep untrusted pull request code off personal runners. Pin toolchains and database major version. Apply [GitHub’s secure workflow checklist](https://docs.github.com/en/actions/reference/security/secure-use). Keep PR builds read-only and separate from any release credentials. Where hosted execution is unavailable, run the local command on trusted changes and label hosted CI unverified.

**Pass when** the older app can start, read, write, replay both receipts and drain work against the expanded schema after reverting the image. Keep the additive migration in place. Delay destructive cleanup until the rollback window closes. Save the tested image IDs and a clean-checkout command.

**Agent review.** Ask for a review of only the release script. Run it from a clean environment missing one assumed tool. Capture a clear failure before any migration begins.

[Continue to product AI](05-ai.md)
