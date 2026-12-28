# Changelog

## 2026-12-29
Sources: S3 changed (R-08 edited, R-11 added), S4 new (team decisions log).
- changed `booking-cancel`: BR-2 fee is now a conflict, 100 in S1 §4.5 against 150 in S3 R-08. New question `booking-cancel#OQ-3` (conflict).
- added `booking-rebook-unassigned`. [S3 sheet Rules R-11]
- resolved `account-sign-in-otp#OQ-1`: lock after 5 wrong codes. [S4 D-1]
- changed `shared-data-model` OQ-2 wording after S3 R-11.

## 2026-12-28
Initial build from S1 (prd.pdf v2.1), S2 (API notes draft 0.4), S3 (business-rules.xlsx).
- Booking statuses (S1 §4.6) placed in `_shared/data-model.md` because five features rely on the lifecycle.
