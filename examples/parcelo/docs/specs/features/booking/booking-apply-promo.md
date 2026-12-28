---
id: booking-apply-promo
title: Apply a promo code to a booking
area: booking
kind: rule-set
platforms: [backend, mobile]
summary: Customer enters one promo code and the quoted price is reduced by a fixed amount or a capped percentage.
keywords: [promo code, promo, coupon, voucher, discount, PROMO_EXPIRED, PROMO_UNKNOWN, PROMO_ALREADY_USED, max_amount]
actors: [customer]
entities: [Promo, Quote]
depends_on: [booking-price-quote]
sources: [S1 §4.3, S2 Promo, S3 sheet Rules R-09]
status: active
updated: 2026-12-28
---

# Apply a promo code to a booking

## Purpose
Lets a customer reduce the price of a booking with a promo code.

## Behavior
The code is sent with the quote request and validated there; the response carries the `discount`. There is no separate promo endpoint. [S2 Promo]

## Alternate and error flows
- **E1 expired**: `PROMO_EXPIRED` (422), "This code has expired." [S1 §4.3] [S2 Promo]
- **E2 unknown**: `PROMO_UNKNOWN` (422), "We don't recognise this code." [S1 §4.3] [S2 Promo]
- **E3 already used**: `PROMO_ALREADY_USED` (422). [S2 Promo]

## Business rules
- **BR-1** - One promo code per booking. [S1 §4.3]
- **BR-2** - Codes are case-insensitive. [S1 §4.3]
- **BR-3** - A code gives either a fixed amount off or a percentage off capped at a maximum amount (`promo.max_amount`). [S1 §4.3] [S3 sheet Rules R-09]
- **BR-4** - A code cannot reduce the price below the minimum price of 200. [S1 §4.3] [S1 §4.2]
- **BR-5** - Each customer may use a given code once. [S1 §4.3]
- **SR-2** (shared) - Amounts are in PKR, rounded half up to whole rupees after all fees and discounts.

## Open questions
- **OQ-1** (gap) - User-facing message for `PROMO_ALREADY_USED` is not stated. [S1 §4.3]
- **OQ-2** (gap) - When does a code count as used: at quote, at booking, or at delivery? Does a cancelled or Unassigned booking give the use back? Not stated. [S1 §4.3]
- **OQ-3** (ambiguity) - Is the percentage taken before or after the peak surcharge? [S1 §4.2] [S1 §4.3]

## Sources
- S1 §4.3 Promo codes
- S2 Promo
- S3 sheet Rules R-09
