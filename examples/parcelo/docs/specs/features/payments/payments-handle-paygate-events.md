---
id: payments-handle-paygate-events
title: Handle PayGate webhook events
area: payments
kind: integration
platforms: [backend]
summary: Receives signed payment events from PayGate and processes each event id once.
keywords: [webhook, PayGate, X-PayGate-Signature, HMAC, payment.authorized, payment.captured, payment.released, payment.failed, duplicate events]
actors: [PayGate]
entities: [Payment]
related: [payments-pay-by-card, payments-release-or-capture-fee]
sources: [S2 Webhooks from PayGate]
status: active
updated: 2026-12-28
---

# Handle PayGate webhook events

## Purpose
Keeps Parcelo's payment records in step with what PayGate actually did.

## Behavior
1. PayGate sends an event to `POST /v1/webhooks/paygate`.
2. System verifies the signature.
3. System processes the event unless that event id was already processed.

## Business rules
- **BR-1** - Events received: `payment.authorized`, `payment.captured`, `payment.released`, `payment.failed`. [S2 Webhooks from PayGate]
- **BR-2** - Requests are verified with the `X-PayGate-Signature` header (HMAC-SHA256). [S2 Webhooks from PayGate]
- **BR-3** - Events may arrive more than once and must be processed once per event id. [S2 Webhooks from PayGate]

## Open questions
- **OQ-1** (gap) - What each event changes in Parcelo (payment record, booking status) is not stated. [S2 Webhooks from PayGate]
- **OQ-2** (gap) - Response to a request with an invalid signature is not stated. [S2 Webhooks from PayGate]
- **OQ-3** (gap) - The event payload fields are not specified. [S2 Webhooks from PayGate]

## Sources
- S2 Webhooks from PayGate
