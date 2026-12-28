---
id: shared-non-functional
title: Non-functional requirements
summary: Global language, data retention and performance requirements.
updated: 2026-12-28
---

# Non-functional requirements

- The app supports English and Urdu. [S1 §7]
- Personal data is retained for 24 months after the last booking. [S1 §7]
- Price calculation responds within 800 ms at the 95th percentile (see `booking-price-quote`). [S1 §7]

## Open questions
- **OQ-1** (gap) - What happens to personal data after 24 months: deletion or anonymisation? Not stated. [S1 §7]
