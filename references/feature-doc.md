# Feature document format

Contents: frontmatter, body sections, writing rules, shared documents, a
complete example.

A feature document is read alone, by a model or a developer working one
ticket. It must give them the behaviour and every rule, in as few lines as
that takes.

## Frontmatter

The index is generated from this block, so it decides whether the document is
ever found.

```yaml
---
id: checkout-apply-coupon
title: Apply a coupon at checkout
area: checkout
kind: flow
platforms: [backend, mobile]
summary: Customer enters a promo code on the cart screen and the order total is recalculated.
keywords: [coupon, promo code, voucher, discount, cart total, COUPON_EXPIRED]
actors: [customer]
entities: [Order, Coupon]
depends_on: [checkout-view-cart]
related: [admin-manage-coupons]
sources: [S1 §4.3, S2 p.12]
status: active
updated: 2026-12-28
---
```

| Field | Required | Rule |
|---|---|---|
| `id` | yes | `<area>-<slug>`, lowercase kebab-case, equal to the file name, never changed |
| `title` | yes | Verb phrase naming one goal |
| `area` | yes | Equal to the parent folder name |
| `kind` | yes | What sort of unit: `flow`, `screen`, `api`, `job`, `integration`, `rule-set`, `report`, `pipeline`, `component`, `config` or another short word that fits |
| `platforms` | yes | Where it is built: `backend`, `web`, `mobile`, `ios`, `android`, `admin`, `data`, `infra` ... |
| `summary` | yes | One sentence, under 200 characters, saying who does what and what happens |
| `keywords` | yes | 5 to 10 terms a ticket would use; see below |
| `actors` | no | Roles or systems that take part |
| `entities` | no | Domain objects read or changed |
| `depends_on` | no | IDs of features whose behaviour this one requires |
| `related` | no | IDs of features that are easily confused with this one or often change together |
| `sources` | yes | Source sections this document was built from |
| `status` | yes | `active`; `draft` when the sources are too thin to describe the behaviour and the gaps are listed as open questions; or `deprecated` |
| `superseded_by` | no | ID that replaces a deprecated document |
| `updated` | yes | `YYYY-MM-DD` of the last content change |

Keep to this plain YAML: one `key: value` per line, lists in `[a, b]` form.
Put a value in double quotes if it contains a colon, a comma or a `#`.

**Keywords are how tickets find the document.** Use the words people will
type in a ticket: the label on the button, the screen name, the endpoint path,
the entity, the error code, common synonyms ("promo code", "voucher"). Skip
words that fit every document ("user", "app", "screen", "data"). Two documents
must not share the same keyword set.

## Body sections

Use these `##` headings, in this order. The four marked required must exist
in every document, plus one of `Flow` or `Behavior`.

```markdown
# <title>

## Purpose                       (required)
Two or three sentences: what this achieves and for whom.

## Scope
- In: ...
- Out: ... (with a source reference when a source excludes it)

## Preconditions
What must be true before it starts: role, state, data.

## Flow                          (or "## Behavior" for non-interactive units)
1. Numbered steps: actor does X, system does Y.

## Alternate and error flows
- **A1 name** (from step 3): what happens instead.
- **E1 name**: condition, result, exact message or code.

## Business rules                (required)
- **BR-1** - rule with exact values. [S1 §4.3]
- **SR-2** (shared) - one-line restatement of a shared rule this feature relies on.

## Data and validation
Table of fields: name, type, required, constraints, source.

## States
States and allowed transitions, when the feature has a lifecycle.

## Platform notes
### Backend / ### Web / ### Mobile ... only what differs per platform.

## Acceptance criteria
Only criteria the sources state. Do not derive new ones.

## Open questions                (required)
- **OQ-1** (gap) - what is missing, why a developer needs it. [S1 §4.3]
- **OQ-2** (conflict) - S1 §4.3 says A; S2 p.12 says B.
Write "None." when there are none.

## Sources                       (required)
- S1 §4.3 Coupons
- S2 p.12 Cart screen

## Team notes
Free space for the team. Never changed or removed by an update.
```

Leave out an optional section when there is nothing to put in it. An empty
heading costs tokens and tells the reader nothing.

Which details belong under `Flow`, `Data and validation` and `Platform notes`
depends on the project type; see `project-types.md`.

## Writing rules

- **Self-contained.** Define a term on first use or restate the shared rule in
  one line. A reader who has seen only this file and the index must be able to
  do the ticket. Link to another document for behaviour that belongs to it;
  do not copy its rules.
- **One rule, one line, one number.** `BR-n` numbers are local to the document
  and permanent: never renumber, never reuse a retired number. Elsewhere a
  rule is referred to as `checkout-apply-coupon#BR-3`.
- **Rules are testable statements.** "Coupon codes are case-insensitive" is a
  rule. "Coupons should work well" is not; if that is all the source says,
  raise an open question.
- **Exact values.** Copy limits, timeouts, formats, enum values, error codes
  and user-facing text exactly. Put user-facing text in quotes.
- **Tables for matrices.** Role by permission, state by transition, variant by
  difference: a table is shorter and clearer than prose.
- **No narrative about the documents.** Not "the PRD mentions that...". State
  the rule and cite it.
- **No implementation advice.** The map records what is required, not how to
  build it, unless a source prescribes the how.
- **Open questions are specific.** Say what is missing and what decision it
  blocks, so the requirements owner can answer in one line.

## Shared documents

Files in `_shared/` use a short frontmatter and whatever body suits them:

```yaml
---
id: shared-cross-cutting-rules
title: Cross-cutting rules
summary: Rules several features rely on, such as sessions, money, time zones and audit.
updated: 2026-12-28
---
```

In `cross-cutting-rules.md`, write each rule as
`- **SR-1** - rule. [S1 §2.1]`. Numbers are global and permanent. Move a rule
here only when more than one feature relies on it; a rule one feature enforces
stays in that feature.

A shared file can end with its own `## Open questions` section, numbered
from `OQ-1` within that file, for gaps that belong to no single feature.

Keep `glossary.md` to terms that have a project-specific meaning.
`data-model.md` lists entities, key fields and relationships as the sources
give them. `roles-and-permissions.md` is a role by capability table.

## Complete example

```markdown
---
id: checkout-apply-coupon
title: Apply a coupon at checkout
area: checkout
kind: flow
platforms: [backend, mobile]
summary: Customer enters a promo code on the cart screen and the order total is recalculated.
keywords: [coupon, promo code, voucher, discount, cart total, COUPON_EXPIRED, COUPON_MIN_SPEND]
actors: [customer]
entities: [Order, Coupon]
depends_on: [checkout-view-cart]
related: [admin-manage-coupons]
sources: [S1 §4.3, S2 p.12]
status: active
updated: 2026-12-28
---

# Apply a coupon at checkout

## Purpose
Lets a signed-in customer reduce the order total with a promo code before
paying.

## Scope
- In: entering, validating, applying and removing one coupon on the cart.
- Out: creating coupons (see `admin-manage-coupons`); stacking several coupons, deferred to phase 2. [S1 §4.3]

## Preconditions
- Customer is signed in and the cart has at least one item.

## Flow
1. Customer taps "Add promo code" on the cart screen and types a code.
2. App sends the code with the cart ID.
3. System validates the code against BR-1 to BR-4.
4. System recalculates the total and returns the discount line.
5. App shows the discount under the subtotal with a "Remove" action.

## Alternate and error flows
- **E1 expired**: code is past its end date. Error `COUPON_EXPIRED`, message "This code has expired."
- **E2 below minimum**: cart subtotal is under the coupon's minimum spend. Error `COUPON_MIN_SPEND`, message "Add {amount} more to use this code."
- **A1 remove**: customer taps "Remove"; total returns to the undiscounted amount.

## Business rules
- **BR-1** - Codes are case-insensitive and trimmed of spaces. [S1 §4.3]
- **BR-2** - One coupon per order. Applying a second replaces the first. [S1 §4.3]
- **BR-3** - A percentage coupon is capped at its `max_discount` amount. [S1 §4.3]
- **BR-4** - Per-customer usage limit: CONFLICT, see OQ-1.
- **SR-3** (shared) - Money is rounded half up to 2 decimals after discounts.

## Data and validation
| Field | Type | Required | Constraints | Source |
|---|---|---|---|---|
| code | string | yes | 4 to 20 characters, A-Z and 0-9 | S1 §4.3 |

## Platform notes
### Backend
- `POST /carts/{id}/coupon` and `DELETE /carts/{id}/coupon`. [S1 §4.3]
### Mobile
- The field is hidden behind the "Add promo code" link until tapped. [S2 p.12]

## Open questions
- **OQ-1** (conflict) - S1 §4.3 says each customer may use a code once; S2 p.12 shows "Used 2 of 3 times". Which limit applies?
- **OQ-2** (gap) - What happens to an applied coupon when the cart changes and drops below the minimum spend? Not stated. [S1 §4.3]

## Sources
- S1 §4.3 Coupons
- S2 p.12 Cart screen
```
