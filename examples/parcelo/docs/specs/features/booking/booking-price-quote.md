---
id: booking-price-quote
title: Quote the price of a booking
area: booking
kind: rule-set
platforms: [backend, mobile]
summary: Calculates the price from parcel size, driving distance and peak surcharge, and returns a quote valid for 3 minutes.
keywords: [price, pricing, quote, fare, base fare, per km, peak surcharge, minimum price, quote_id, distance]
actors: [customer]
entities: [Quote]
related: [booking-apply-promo, booking-create]
sources: [S1 §4.2, S1 §7, S2 Bookings, S3 sheet Rules R-05, S3 sheet Rules R-06]
status: active
updated: 2026-12-28
---

# Quote the price of a booking

## Purpose
Shows the customer what a booking will cost before they confirm, and fixes that price for a short time.

## Scope
- In: base fare, distance fare, peak surcharge, minimum price, quote validity.
- Out: promo discounts (see `booking-apply-promo`); fragile handling add-on of +75 PKR, marked Dropped. [S3 sheet Rules R-06]

## Behavior
1. App sends pickup, drop-off, size and optional promo code.
2. System calculates price = base fare + distance fare for the size.
3. System applies the peak surcharge when it applies, then any promo discount.
4. System returns `{price, distance_km, surcharge, discount, quote_id}`.

## Business rules
- **BR-1** - Fares by size: [S1 §4.2]

  | Size | Base fare | Per km |
  |---|---|---|
  | Small | 150 | 25 |
  | Medium | 250 | 35 |
  | Large | 400 | 50 |
- **BR-2** - Distance is the driving distance between pickup and drop-off, rounded up to the next whole km. [S1 §4.2]
- **BR-3** - Between 17:00 and 20:00 a peak surcharge of 20% applies to the total. [S1 §4.2] [S3 sheet Rules R-05]
- **BR-4** - Minimum price is 200. [S1 §4.2]
- **BR-5** - A quote is valid for 3 minutes. [S2 Bookings]
- **BR-6** - Price calculation responds within 800 ms at the 95th percentile. [S1 §7]
- **SR-2** (shared) - Amounts are in PKR, rounded half up to whole rupees after all fees and discounts.
- **SR-3** (shared) - Times are evaluated in Asia/Karachi time regardless of device time zone.

## Platform notes
### Backend
- `POST /v1/bookings/quote {pickup, dropoff, size, promo_code?}`. [S2 Bookings]

## Open questions
- **OQ-1** (ambiguity) - Is the minimum price of 200 applied before or after the peak surcharge? S1 §4.2 supports both readings.
- **OQ-2** (ambiguity) - Is the surcharge decided by the time of the quote or the time the booking is confirmed? A quote made at 16:59 can be confirmed at 17:01. [S1 §4.2] [S2 Bookings]
- **OQ-3** (gap) - Whether 17:00 and 20:00 themselves are inside the peak window is not stated. [S1 §4.2]

## Sources
- S1 §4.2 Pricing; S1 §7 Non-functional
- S2 Bookings (quote)
- S3 sheet Rules R-05, R-06
