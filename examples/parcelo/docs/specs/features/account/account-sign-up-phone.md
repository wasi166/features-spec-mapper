---
id: account-sign-up-phone
title: Sign up with a phone number
area: account
kind: flow
platforms: [backend, mobile]
summary: New customer verifies a mobile number with an SMS one-time code, then enters a name and accepts the terms.
keywords: [sign up, register, registration, OTP, one-time code, SMS code, OTP_RATE_LIMITED, is_new_user, resend code]
actors: [customer]
entities: [Account]
related: [account-sign-in-otp]
sources: [S1 §3.1, S2 Auth]
status: active
updated: 2026-12-28
---

# Sign up with a phone number

## Purpose
Creates a customer account tied to one verified mobile number.

## Flow
1. Customer enters a mobile number.
2. System sends a 6-digit one-time code by SMS.
3. Customer enters the code; system verifies it and returns `is_new_user: true`.
4. Customer enters full name and accepts the terms.
5. Account is created and the customer is signed in.

## Alternate and error flows
- **E1 number already registered**: show "This number already has an account. Sign in instead." [S1 §3.1]
- **E2 wrong code**: `OTP_INVALID` (401). [S2 Auth]
- **E3 expired code**: `OTP_EXPIRED` (401). [S2 Auth]
- **E4 too many requests**: `OTP_RATE_LIMITED` (429). [S2 Auth]

## Business rules
- **BR-1** - The one-time code has 6 digits and is valid for 5 minutes. [S1 §3.1]
- **BR-2** - A new code may be requested after 60 seconds. [S1 §3.1]
- **BR-3** - At most 5 codes per number per hour. [S1 §3.1] [S2 Auth]
- **BR-4** - Full name is 2 to 60 characters. [S1 §3.1]
- **BR-5** - A phone number can belong to only one account. [S1 §3.1]
- **BR-6** - The customer must accept the terms before the account is created. [S1 §3.1]

## Platform notes
### Backend
- `POST /v1/auth/otp/request {phone}` returns 204. [S2 Auth]
- `POST /v1/auth/otp/verify {phone, code}` returns `{access_token, is_new_user}`. [S2 Auth]

## Open questions
- **OQ-1** (gap) - No endpoint is specified for submitting the name and terms acceptance after verification. [S2 Auth]
- **OQ-2** (gap) - Accepted phone number format and countries are not stated. [S1 §3.1]
- **OQ-3** (ambiguity) - E1: is "already registered" detected when the number is entered or after the code is verified? S1 §3.1 does not say, and the verify response only returns `is_new_user`.

## Sources
- S1 §3.1 Sign up with phone number
- S2 Auth
