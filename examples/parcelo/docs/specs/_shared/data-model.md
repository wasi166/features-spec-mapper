---
id: shared-data-model
title: Data model and booking lifecycle
summary: Booking statuses and allowed transitions, with the API status names.
updated: 2026-12-29
---

# Data model and booking lifecycle

## Booking statuses

| Status (product) | API value | Final |
|---|---|---|
| Searching | `SEARCHING` | no |
| Assigned | `ASSIGNED` | no |
| Picked up | `PICKED_UP` | no |
| Delivered | `DELIVERED` | yes |
| Unassigned | `UNASSIGNED` | not stated |
| Cancelled | `CANCELLED` | not stated |

[S1 §4.6] [S2 Bookings]

## Allowed transitions

- Searching -> Assigned -> Picked up -> Delivered
- Searching -> Unassigned
- Searching or Assigned -> Cancelled

A delivered booking is final. [S1 §4.6]

## Open questions
- **OQ-1** (conflict) - S1 §4.6 allows Cancelled only from Searching or Assigned, but S3 sheet Admin A-01 lets support agents cancel "at any status before Delivered", which includes Picked up. Is Picked up -> Cancelled allowed for agents?
- **OQ-2** (gap) - Is Unassigned a final status? S3 sheet Rules R-11 lets the customer rebook, but does not say whether that reuses the booking or creates a new one. [S1 §4.6]
