---
id: tracking-live-map
title: Track the courier on a live map
area: tracking
kind: screen
platforms: [mobile, backend]
summary: From Assigned until Delivered the customer sees the courier's position on a map, refreshed every 10 seconds.
keywords: [live tracking, tracking screen, courier location, map, position, server-sent events, SSE, location unavailable, last known position]
actors: [customer, courier]
entities: [Booking, CourierPosition]
related: [tracking-status-notifications]
sources: [S1 §6.1, S2 Tracking]
status: active
updated: 2026-12-28
---

# Track the courier on a live map

## Purpose
Shows the customer where their courier is while the booking is in progress.

## Behavior
1. Customer opens the tracking screen of a booking.
2. App opens the position stream and shows the courier on a map.
3. The marker moves as positions arrive.

## Alternate and error flows
- **E1 stale position**: no position received for 60 seconds. App shows "Courier location is temporarily unavailable" and keeps the last known position. [S1 §6.1]

## Business rules
- **BR-1** - Tracking is available from Assigned until Delivered. [S1 §6.1]
- **BR-2** - The position refreshes every 10 seconds. [S1 §6.1] [S2 Tracking]

## Platform notes
### Backend
- `GET /v1/bookings/{id}/track` opens a server-sent events stream of `{lat, lng, at}`. [S2 Tracking]
- Couriers post positions every 10 s. [S2 Tracking]

## Open questions
- **OQ-1** (gap) - What the tracking screen shows before Assigned and after Delivered is not stated. [S1 §6.1]
- **OQ-2** (gap) - Whether tracking continues while the app is in the background is not stated. [S1 §6.1]

## Sources
- S1 §6.1 Live tracking
- S2 Tracking
