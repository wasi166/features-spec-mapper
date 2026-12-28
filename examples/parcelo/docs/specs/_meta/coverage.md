# Coverage ledger

| Source | Section | Mapped to | Note |
|---|---|---|---|
| S1 | §1 Introduction | - | not a requirement; summary used in project.json |
| S1 | §1.1 Out of scope | booking-create | recorded under Scope: Out |
| S1 | §2.1 Sessions | shared-cross-cutting-rules | SR-1 |
| S1 | §2.2 Money | shared-cross-cutting-rules | SR-2 |
| S1 | §2.3 Time | shared-cross-cutting-rules | SR-3 |
| S1 | §3.1 Sign up | account-sign-up-phone | |
| S1 | §3.2 Sign in | account-sign-in-otp | |
| S1 | §3.3 Saved addresses | account-manage-addresses | |
| S1 | §4.1 Create a booking | booking-create | |
| S1 | §4.2 Pricing | booking-price-quote | |
| S1 | §4.3 Promo codes | booking-apply-promo | |
| S1 | §4.4 Courier matching | booking-match-courier | |
| S1 | §4.5 Cancel a booking | booking-cancel | |
| S1 | §4.6 Booking statuses | shared-data-model | lifecycle used by several features |
| S1 | §5.1 Pay by card | payments-pay-by-card | |
| S1 | §5.2 Refunds | payments-release-or-capture-fee | |
| S1 | §6.1 Live tracking | tracking-live-map | |
| S1 | §6.2 Push notifications | tracking-status-notifications | |
| S1 | §7 Non-functional | shared-non-functional, booking-price-quote | response time also in the quote doc |
| S2 | Conventions | shared-api-conventions | |
| S2 | Auth | account-sign-up-phone, account-sign-in-otp | |
| S2 | Bookings | booking-price-quote, booking-create, booking-cancel | |
| S2 | Promo | booking-apply-promo | |
| S2 | Webhooks from PayGate | payments-handle-paygate-events | |
| S2 | Tracking | tracking-live-map | |
| S3 | sheet Rules R-01, R-02 | account-manage-addresses | |
| S3 | sheet Rules R-03, R-04 | booking-create | |
| S3 | sheet Rules R-05 | booking-price-quote | |
| S3 | sheet Rules R-06 | booking-price-quote | status Dropped; recorded under Scope: Out |
| S3 | sheet Rules R-07 | booking-match-courier | |
| S3 | sheet Rules R-08 | booking-cancel | |
| S3 | sheet Rules R-09 | booking-apply-promo | |
| S3 | sheet Rules R-10 | tracking-status-notifications | |
| S3 | sheet Rules R-11 | booking-rebook-unassigned | |
| S4 | D-1 | account-sign-in-otp | |
| S3 | sheet Admin A-01, A-02 | admin-cancel-booking | |
