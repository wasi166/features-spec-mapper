---
id: account-sign-in-otp
title: Sign in with a one-time code
area: account
kind: flow
platforms: [backend, mobile]
summary: Returning customer signs in with their phone number and an SMS one-time code; repeated wrong codes lock the number.
keywords: [sign in, login, log in, OTP, lockout, locked out, wrong code, failed attempts, ACCOUNT_LOCKED, OTP_INVALID, too many attempts]
actors: [customer]
entities: [Account, Session]
related: [account-sign-up-phone]
sources: [S1 §3.2, S2 Auth, S4 D-1]
status: active
updated: 2026-12-29
---

# Sign in with a one-time code

## Purpose
Lets an existing customer start a session without a password.

## Flow
1. Customer enters their phone number.
2. System sends a one-time code by SMS, under the same code rules as sign up (BR-1 to BR-3 below).
3. Customer enters the code; system returns an access token with `is_new_user: false`.

## Alternate and error flows
- **E1 wrong code**: `OTP_INVALID` (401). [S2 Auth]
- **E2 expired code**: `OTP_EXPIRED` (401). [S2 Auth]
- **E3 locked**: `ACCOUNT_LOCKED` (423); app shows "Too many attempts. Try again in 15 minutes." [S1 §3.2] [S2 Auth]
- **E4 too many requests**: `OTP_RATE_LIMITED` (429). [S2 Auth]

## Business rules
- **BR-1** - The one-time code has 6 digits and is valid for 5 minutes. [S1 §3.1]
- **BR-2** - A new code may be requested after 60 seconds. [S1 §3.1]
- **BR-3** - At most 5 codes per number per hour. [S1 §3.1] [S2 Auth]
- **BR-4** - After 5 wrong codes in a row the number is locked. [S1 §3.2] [S4 D-1]
- **BR-5** - A locked number stays locked for 15 minutes. [S1 §3.2] [S2 Auth]
- **SR-1** (shared) - A session ends after 30 minutes without activity; the customer signs in again.

## Platform notes
### Backend
- `POST /v1/auth/otp/request {phone}` returns 204. [S2 Auth]
- `POST /v1/auth/otp/verify {phone, code}` returns `{access_token, is_new_user}`. [S2 Auth]

## Open questions
- **OQ-2** (gap) - Does a successful sign-in or the end of the lock reset the wrong-code counter? Not stated. [S1 §3.2]
- **OQ-3** (gap) - Behaviour when the number has no account is not stated. [S1 §3.2]

## Sources
- S1 §3.2 Sign in (code rules from §3.1)
- S2 Auth
- S4 D-1 (lockout threshold)
