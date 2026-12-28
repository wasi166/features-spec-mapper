---
id: booking-match-courier
title: Match a courier to a booking
area: booking
kind: job
platforms: [backend]
summary: Offers a Searching booking to the nearest available couriers in turn until one accepts or 10 minutes pass.
keywords: [courier matching, dispatch, assign courier, nearest courier, search radius, Unassigned, no courier available, offer timeout]
actors: [system, courier]
entities: [Booking, Courier]
depends_on: [booking-create]
related: [payments-release-or-capture-fee, tracking-status-notifications]
sources: [S1 §4.4, S3 sheet Rules R-07]
status: active
updated: 2026-12-28
---

# Match a courier to a booking

## Purpose
Finds a courier for a newly created booking, or tells the customer that none is available.

## Behavior
1. Starts when a booking is created in status Searching.
2. System offers the booking to the nearest available courier within the search radius of the pickup.
3. If the courier accepts, the booking moves to Assigned.
4. If the courier declines or does not answer in time, the booking is offered to the next nearest.
5. If no courier accepts in time, the booking moves to Unassigned.

## Business rules
- **BR-1** - Search radius is 5 km from the pickup. [S1 §4.4] [S3 sheet Rules R-07]
- **BR-2** - The radius expands to 8 km after 5 minutes. [S3 sheet Rules R-07]
- **BR-3** - A courier has 30 seconds to accept an offer. [S1 §4.4]
- **BR-4** - If no courier accepts within 10 minutes the booking moves to Unassigned. [S1 §4.4]
- **BR-5** - On Unassigned the customer is notified "No courier is available right now" and is not charged. [S1 §4.4]

## Open questions
- **OQ-1** (gap) - What makes a courier "available" is not defined. [S1 §4.4]
- **OQ-2** (gap) - Can a courier who declined be offered the same booking again, for example after the radius expands? Not stated. [S1 §4.4]
- **OQ-3** (gap) - The channel for the "No courier is available right now" notice (push, SMS, in-app) is not stated; S1 §6.2 lists push notifications only for Assigned, Picked up and Delivered.

## Sources
- S1 §4.4 Courier matching
- S3 sheet Rules R-07
