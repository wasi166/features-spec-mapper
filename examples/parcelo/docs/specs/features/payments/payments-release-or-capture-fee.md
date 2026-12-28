---
id: payments-release-or-capture-fee
title: Release the authorisation or capture the cancellation fee
area: payments
kind: rule-set
platforms: [backend]
summary: When a booking is Unassigned or cancelled, the card authorisation is released in full or only the cancellation fee is captured.
keywords: [refund, release authorisation, cancellation fee capture, void, Unassigned, not charged, partial capture]
actors: [system, PayGate]
entities: [Payment, Booking]
depends_on: [payments-pay-by-card]
related: [booking-cancel, booking-match-courier, admin-cancel-booking]
sources: [S1 §5.2, S1 §4.4]
status: active
updated: 2026-12-28
---

# Release the authorisation or capture the cancellation fee

## Purpose
Makes sure a customer is charged nothing, or only the cancellation fee, when a booking does not go ahead.

## Behavior
| Trigger | Payment action |
|---|---|
| Booking becomes Unassigned | Release the authorisation in full |
| Booking cancelled free of charge | Release the authorisation in full |
| Booking cancelled with a cancellation fee | Capture only the fee; release the rest |

## Business rules
- **BR-1** - When a booking becomes Unassigned or is cancelled free of charge, the authorisation is released in full. [S1 §5.2] [S1 §4.4]
- **BR-2** - When a cancellation fee applies, only the fee is captured and the rest is released. [S1 §5.2]

## Open questions
- **OQ-1** (ambiguity) - "Refunds should be processed quickly" gives no measurable time. What is the required time to release or refund? [S1 §5.2]
- **OQ-2** (gap) - What happens when the release or the fee capture fails at PayGate is not stated. [S1 §5.2]

## Sources
- S1 §5.2 Refunds; S1 §4.4 (not charged when Unassigned)
