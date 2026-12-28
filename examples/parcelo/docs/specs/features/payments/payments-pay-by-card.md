---
id: payments-pay-by-card
title: Pay for a booking by saved card
area: payments
kind: flow
platforms: [backend, mobile]
summary: The saved card is authorised for the full price when the booking is confirmed and captured when the parcel is delivered.
keywords: [card payment, authorisation, capture, saved card, card token, PAYMENT_DECLINED, payment failed, PayGate, last four]
actors: [customer, PayGate]
entities: [Payment, Card, Booking]
related: [payments-release-or-capture-fee, payments-handle-paygate-events]
sources: [S1 §5.1, S2 Bookings]
status: active
updated: 2026-12-28
---

# Pay for a booking by saved card

## Purpose
Secures payment before a courier is sent and takes it only once the parcel is delivered.

## Flow
1. Customer confirms a booking with a saved card (`card_id`).
2. System asks PayGate to authorise the full price.
3. On success the booking is created.
4. When the booking becomes Delivered the authorised amount is captured.

## Alternate and error flows
- **E1 authorisation fails**: the booking is not created. `PAYMENT_DECLINED` (402), "Payment failed. Try another card." [S1 §5.1] [S2 Bookings]

## Business rules
- **BR-1** - The card is authorised for the full price when the booking is confirmed. [S1 §5.1]
- **BR-2** - The payment is captured when the parcel is delivered. [S1 §5.1]
- **BR-3** - Card data is held by the payment provider (PayGate); Parcelo stores only the token, brand and last four digits. [S1 §5.1]
- **SR-2** (shared) - Amounts are in PKR, rounded half up to whole rupees after all fees and discounts.

## Open questions
- **OQ-1** (gap) - How a customer adds, lists or removes a saved card is not specified in any source. [S1 §5.1]
- **OQ-2** (gap) - What happens if capture fails at delivery is not stated. [S1 §5.1]

## Sources
- S1 §5.1 Pay by card
- S2 Bookings (`PAYMENT_DECLINED`)
