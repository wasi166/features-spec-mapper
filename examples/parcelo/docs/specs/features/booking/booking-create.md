---
id: booking-create
title: Create a booking
area: booking
kind: flow
platforms: [backend, mobile]
summary: Customer picks addresses and parcel size, sees the price and confirms; the booking starts in Searching.
keywords: [create booking, book a courier, new booking, parcel size, service area, service hours, OUT_OF_SERVICE_AREA, CLOSED, QUOTE_EXPIRED, Idempotency-Key, note to courier]
actors: [customer]
entities: [Booking, Quote, Address]
depends_on: [booking-price-quote, payments-pay-by-card, booking-match-courier]
related: [account-manage-addresses]
sources: [S1 §4.1, S1 §1.1, S2 Bookings, S3 sheet Rules R-03, S3 sheet Rules R-04]
status: active
updated: 2026-12-28
---

# Create a booking

## Purpose
Lets a signed-in customer book a same-day pickup and delivery of one parcel.

## Scope
- In: choosing addresses, size and note; confirming a quoted price; creating the booking.
- Out: scheduled pickups for a future date (phase 2), multi-parcel bookings, cash on delivery. [S1 §1.1]

## Flow
1. Customer chooses pickup and drop-off addresses, a parcel size and an optional note to the courier.
2. System shows the price (see `booking-price-quote`).
3. Customer confirms with a saved card.
4. System authorises the card (see `payments-pay-by-card`).
5. Booking is created in status Searching and courier matching starts (see `booking-match-courier`).

## Alternate and error flows
- **E1 closed**: outside service hours. `CLOSED` (422), "We're closed. Book between 8 am and 8 pm." [S1 §4.1] [S2 Bookings]
- **E2 outside service area**: `OUT_OF_SERVICE_AREA` (422). [S2 Bookings]
- **E3 quote expired**: `QUOTE_EXPIRED` (409). [S2 Bookings]
- **E4 payment declined**: `PAYMENT_DECLINED` (402); the booking is not created. [S1 §5.1] [S2 Bookings]

## Business rules
- **BR-1** - Parcel sizes: Small up to 2 kg, Medium up to 10 kg, Large up to 25 kg. [S1 §4.1]
- **BR-2** - Pickup and drop-off must both be inside the service area. [S1 §4.1]
- **BR-3** - Pickup and drop-off must not be the same address. [S1 §4.1]
- **BR-4** - Bookings are accepted between 08:00 and 20:00, daily including public holidays. [S1 §4.1] [S3 sheet Rules R-04]
- **BR-5** - The note to the courier is optional, max 140 characters. [S1 §4.1] [S3 sheet Rules R-03]
- **BR-6** - The price is shown before the customer confirms. [S1 §4.1]
- **BR-7** - `Idempotency-Key` header is required; repeating a key returns the original booking. [S2 Bookings]
- **SR-3** (shared) - Times are evaluated in Asia/Karachi time regardless of device time zone.

## Platform notes
### Backend
- `POST /v1/bookings {quote_id, card_id, note?}` returns the booking. [S2 Bookings]
- `GET /v1/bookings/{id}` returns the booking with its status. [S2 Bookings]

## Open questions
- **OQ-1** (gap) - User-facing messages for `OUT_OF_SERVICE_AREA`, `QUOTE_EXPIRED` and for pickup equal to drop-off are not stated. [S1 §4.1]
- **OQ-2** (gap) - The service area itself is not defined. [S1 §4.1]
- **OQ-3** (gap) - What the customer sees for a parcel over 25 kg is not stated. [S1 §4.1]

## Sources
- S1 §4.1 Create a booking; S1 §1.1 Out of scope
- S2 Bookings
- S3 sheet Rules R-03, R-04
