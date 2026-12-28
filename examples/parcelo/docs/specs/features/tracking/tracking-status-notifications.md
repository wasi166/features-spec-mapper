---
id: tracking-status-notifications
title: Notify the customer of booking status changes
area: tracking
kind: integration
platforms: [backend, mobile]
summary: Sends a push notification when a booking is Assigned, Picked up or Delivered, with SMS as fallback when push is denied.
keywords: [push notification, notification text, SMS fallback, push permission denied, courier on the way, parcel collected, parcel delivered, deep link]
actors: [system, customer]
entities: [Booking, Notification]
related: [tracking-live-map, booking-match-courier]
sources: [S1 §6.2, S3 sheet Rules R-10]
status: active
updated: 2026-12-28
---

# Notify the customer of booking status changes

## Purpose
Keeps the customer informed of progress without having to open the app.

## Behavior
| Status reached | Message |
|---|---|
| Assigned | "Your courier {name} is on the way" |
| Picked up | "Your parcel has been collected" |
| Delivered | "Your parcel has been delivered" |

[S1 §6.2]

## Business rules
- **BR-1** - A push notification is sent when the booking becomes Assigned, Picked up and Delivered, with the messages above. [S1 §6.2]
- **BR-2** - Tapping a notification opens the booking's tracking screen. [S1 §6.2]
- **BR-3** - If push permission is denied, the same messages are sent by SMS. [S1 §6.2] [S3 sheet Rules R-10]

## Open questions
- **OQ-1** (gap) - Urdu versions of the messages are not provided, though the app supports English and Urdu. [S1 §7]
- **OQ-2** (gap) - Are Unassigned and Cancelled notified by push? S1 §4.4 requires a "No courier is available right now" notice but S1 §6.2 does not list it.

## Sources
- S1 §6.2 Push notifications
- S3 sheet Rules R-10
