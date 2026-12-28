---
id: account-manage-addresses
title: Manage saved addresses
area: account
kind: flow
platforms: [mobile, backend]
summary: Customer saves, labels, edits and deletes up to 10 addresses and may mark one as default.
keywords: [saved addresses, address book, default address, map pin, directions, Home Work Other, address label]
actors: [customer]
entities: [Address]
related: [booking-create]
sources: [S1 §3.3, S3 sheet Rules R-01, S3 sheet Rules R-02]
status: active
updated: 2026-12-28
---

# Manage saved addresses

## Purpose
Lets a customer keep addresses they use often so bookings are quicker to create.

## Behavior
A signed-in customer can add, edit and delete saved addresses and mark one as the default.

## Business rules
- **BR-1** - A customer can save up to 10 addresses. [S1 §3.3] [S3 sheet Rules R-01]
- **BR-2** - The label must be one of Home, Work, Other. [S1 §3.3] [S3 sheet Rules R-02]
- **BR-3** - Each address has a map pin and free-text directions of at most 200 characters. [S1 §3.3]
- **BR-4** - One address can be marked default. [S1 §3.3]
- **BR-5** - Deleting the default address leaves no default. [S1 §3.3]
- **SR-1** (shared) - A session ends after 30 minutes without activity; the customer signs in again.

## Data and validation
| Field | Type | Required | Constraints | Source |
|---|---|---|---|---|
| label | enum | yes | Home, Work, Other | S1 §3.3 |
| pin | lat/lng | yes | not stated | S1 §3.3 |
| directions | string | not stated | max 200 characters | S1 §3.3 |
| is_default | boolean | no | at most one per customer | S1 §3.3 |

## Open questions
- **OQ-1** (gap) - No API endpoints are specified for addresses. [S2]
- **OQ-2** (gap) - Message shown when adding an 11th address is not stated. [S1 §3.3]
- **OQ-3** (gap) - May several addresses share the same label (two "Work" addresses)? Not stated. [S1 §3.3]
- **OQ-4** (gap) - Must a saved address be inside the service area? Not stated. [S1 §3.3]

## Sources
- S1 §3.3 Saved addresses
- S3 sheet Rules R-01, R-02
