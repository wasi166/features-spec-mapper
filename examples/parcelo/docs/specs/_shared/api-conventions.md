---
id: shared-api-conventions
title: API conventions
summary: Base path, auth scheme, error body and pagination common to all platform endpoints.
updated: 2026-12-28
---

# API conventions

- All endpoints are under `/v1`, JSON, bearer token. [S2 Conventions]
- Errors use the body `{"code": "...", "message": "..."}`. [S2 Conventions]
- Lists are paginated with `?cursor=` and return at most 50 items. [S2 Conventions]

## Open questions
None.
