---
id: booking-cancel
title: Cancel a booking as a customer
area: booking
kind: flow
platforms: [backend, mobile]
summary: Customer cancels a booking, free before a courier is assigned and for a fee after assignment until pickup.
keywords: [cancel booking, cancellation, cancellation fee, CANNOT_CANCEL, Cancelled]
actors: [customer]
entities: [Booking]
depends_on: [payments-release-or-capture-fee]
related: [admin-cancel-booking]
sources: [S1 §4.5, S2 Bookings, S3 sheet Rules R-08]
status: active
updated: 2026-12-29
---

# Cancel a booking as a customer

## Purpose
Lets a customer call off a booking before the parcel is collected.

## Scope
- In: cancellation by the customer.
- Out: cancellation by a support agent (see `admin-cancel-booking`).

## Flow
1. Customer chooses to cancel a booking.
2. System checks the status against BR-1 to BR-3.
3. Booking moves to Cancelled and payment is settled (see `payments-release-or-capture-fee`).

## Alternate and error flows
- **E1 too late**: status is `PICKED_UP` or later. `CANNOT_CANCEL` (409). [S2 Bookings]

## Business rules
- **BR-1** - Cancellation is free of charge until a courier is assigned. [S1 §4.5]
- **BR-2** - After assignment and before pickup, a cancellation fee applies. Amount: CONFLICT, see OQ-3. [S1 §4.5] [S3 sheet Rules R-08]
- **BR-3** - After pickup the customer cannot cancel. [S1 §4.5]

## States
| Status when cancelling | Result | Fee |
|---|---|---|
| Searching | Cancelled | none |
| Assigned | Cancelled | see OQ-3 |
| Picked up, Delivered | refused, `CANNOT_CANCEL` | - |

## Platform notes
### Backend
- `POST /v1/bookings/{id}/cancel` returns the booking. [S2 Bookings]

## Open questions
- **OQ-1** (gap) - Is the customer shown the fee and asked to confirm before a paid cancellation? Not stated. [S1 §4.5]
- **OQ-2** (gap) - Result of cancelling a booking that is already Unassigned or Cancelled is not stated. [S2 Bookings]
- **OQ-3** (conflict) - S1 §4.5 sets the cancellation fee at 100; S3 sheet Rules R-08 now says 150 PKR. Which amount applies?

## Sources
- S1 §4.5 Cancel a booking
- S2 Bookings (cancel)
- S3 sheet Rules R-08
