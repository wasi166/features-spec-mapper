---
id: admin-cancel-booking
title: Cancel a booking as a support agent
area: admin
kind: flow
platforms: [admin, backend]
summary: Support agent cancels a booking at any status before Delivered with no fee, and the action is written to the audit log.
keywords: [support agent, admin cancel, agent cancellation, audit log, cancellation reason, back office]
actors: [support agent]
entities: [Booking, AuditLog]
related: [booking-cancel, payments-release-or-capture-fee]
sources: [S3 sheet Admin A-01, S3 sheet Admin A-02]
status: active
updated: 2026-12-28
---

# Cancel a booking as a support agent

## Purpose
Lets support resolve a problem booking on the customer's behalf without charging a fee.

## Behavior
1. Agent selects a booking that is not Delivered and cancels it with a reason.
2. Booking is cancelled with no fee.
3. An audit log entry is written.

## Business rules
- **BR-1** - Support agents can cancel a booking at any status before Delivered with no fee. [S3 sheet Admin A-01]
- **BR-2** - Every admin cancellation records agent id, reason and time in the audit log. [S3 sheet Admin A-02]

## Open questions
- **OQ-1** (conflict) - S3 sheet Admin A-01 allows cancelling a Picked up booking; S1 §4.6 allows Cancelled only from Searching or Assigned. Which applies to agents?
- **OQ-2** (gap) - No admin screen or endpoint is specified for this action. [S3 sheet Admin A-01]
- **OQ-3** (gap) - What happens to a parcel already picked up when an agent cancels is not stated. [S3 sheet Admin A-01]
- **OQ-4** (gap) - Whether the reason is free text or a fixed list is not stated. [S3 sheet Admin A-02]

## Sources
- S3 sheet Admin A-01, A-02
