---
id: booking-rebook-unassigned
title: Rebook an Unassigned booking
area: booking
kind: flow
platforms: [mobile, backend]
summary: Customer rebooks a booking that found no courier with one tap, after getting a new quote.
keywords: [rebook, book again, retry booking, Unassigned, no courier available, one tap]
actors: [customer]
entities: [Booking, Quote]
depends_on: [booking-price-quote]
related: [booking-match-courier, booking-create]
sources: [S3 sheet Rules R-11]
status: draft
updated: 2026-12-29
---

# Rebook an Unassigned booking

## Purpose
Lets a customer try again quickly when no courier was found.

## Behavior
1. Customer taps rebook on an Unassigned booking.
2. System produces a new quote for the same details.
3. Customer confirms and courier matching starts again.

## Business rules
- **BR-1** - The customer can rebook an Unassigned booking with one tap. [S3 sheet Rules R-11]
- **BR-2** - A new quote is required. [S3 sheet Rules R-11]

## Open questions
- **OQ-1** (gap) - Does rebooking create a new booking or move the same booking back to Searching? S1 §4.6 has no transition out of Unassigned.
- **OQ-2** (gap) - No endpoint or screen is specified for rebooking. [S3 sheet Rules R-11]
- **OQ-3** (ambiguity) - "One tap" and "a new quote is required" pull apart: does the customer see and confirm the new price, or is it accepted automatically? [S3 sheet Rules R-11]

## Sources
- S3 sheet Rules R-11
