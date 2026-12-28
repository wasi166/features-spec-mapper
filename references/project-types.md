# Project types

Work out the type from what the documents describe, not from their titles.
A project is often several types; list each one in `_meta/project.json` and
apply each type's guidance to the features that touch it.

## Recognising the type

| Type | Signals in the documents |
|---|---|
| `backend` | Endpoints, request and response fields, status codes, services, queues, webhooks, database entities, scheduled jobs, rate limits, third-party APIs |
| `web` | Pages, routes, forms, tables, filters, browser support, responsive breakpoints, SEO, accessibility levels |
| `mobile` | Screens, navigation stacks or tabs, gestures, push notifications, offline behaviour, device permissions, app store rules, iOS or Android version targets |
| `admin` | Back-office or operator screens, moderation, bulk actions, audit logs, role management |
| `data` | Pipelines, sources and sinks, schedules, transformations, schemas, data quality rules, reports, dashboards, model training or evaluation |
| `cli` / `library` | Commands, flags, exit codes, config files, public functions, versioning and compatibility promises |
| `desktop` | Windows, menus, file handling, installers, auto-update, OS integration |
| `embedded` / `iot` | Devices, sensors, firmware, protocols, power and memory limits, telemetry |
| `infra` | Environments, deployment, scaling, backups, monitoring, access control |

When the signals do not settle it, ask the user one question rather than
guess, because the type decides how features are sliced.

## What a feature is, by type

| Type | Slice by | Typical `kind` |
|---|---|---|
| `backend` | Use case or business operation, not by endpoint. One use case may span several endpoints; put them in one document. Give background jobs, event consumers and external integrations their own documents. | `api`, `job`, `integration`, `rule-set` |
| `web` | User flow first; a page gets its own document when it has rules beyond one flow (a dashboard, a complex list with filters). | `flow`, `screen`, `component` |
| `mobile` | User flow, as on web. Device capabilities with their own rules (push, deep links, offline sync, biometrics) get their own documents. | `flow`, `screen`, `integration` |
| `admin` | Operator task: "Refund an order", "Suspend an account". | `flow`, `screen` |
| `data` | One pipeline, dataset or report per document. | `pipeline`, `report`, `rule-set` |
| `cli` / `library` | One command or one public capability per document. | `component`, `api` |
| `infra` | One environment concern or procedure per document. | `config`, `job` |

For a project with several platforms, slice by the business capability. The
customer placing an order is one feature even though a mobile screen and three
endpoints are involved. The business rules are written once; what differs goes
under `Platform notes`.

## What each type's documents must capture

Capture these when the sources provide them. When a developer would need one
and the sources are silent, raise an open question of type `gap`; do not fill
it in.

**Backend**
- Endpoints or operations: method and path, or message name
- Request and response fields with types and constraints
- Status and error codes with the condition for each
- Authentication and the role allowed
- Side effects: records written, events published, emails or notifications sent
- Idempotency, retries, rate limits, timeouts
- For jobs: schedule, trigger, what happens on failure

**Web**
- Route and entry points
- Each state of the screen: loading, empty, error, success, partial
- Form fields, validation rules, exact messages
- What is visible or enabled per role
- Navigation after each action
- Responsive, accessibility and browser requirements stated for this feature

**Mobile**
- Everything listed for web that applies, plus:
- Offline behaviour and what syncs when the connection returns
- Device permissions and what happens when they are denied
- Push notifications: trigger, text, tap target
- Deep links
- Differences between iOS and Android
- Behaviour on backgrounding, interruption and app restart

**Admin**
- Who may do it, and any approval step
- Bulk behaviour and limits
- What is written to the audit log
- Effects on end users

**Data**
- Inputs and outputs with schemas
- Schedule or trigger, and freshness expectations
- Transformations and business definitions of each metric
- Data quality rules and what happens to bad records
- Backfill and reprocessing rules
- Retention and privacy constraints

**CLI / library**
- Synopsis, arguments, flags, defaults
- Output format, exit codes, error messages
- Config and environment variables
- Compatibility promises

**Infra**
- Environments it applies to
- Targets: availability, recovery time, capacity
- Procedure steps and who may run them
- Alerts and thresholds

## Shared files worth creating, by type

| File | Create when |
|---|---|
| `glossary.md` | The sources use project-specific terms or abbreviations |
| `roles-and-permissions.md` | More than two roles, or permissions referenced by several features |
| `data-model.md` | Entities are referenced by several features (most backend and data projects) |
| `cross-cutting-rules.md` | Any rule relied on by more than one feature |
| `non-functional.md` | Global performance, security, compliance, localisation or accessibility requirements |
| `api-conventions.md` | Backend sources define common error format, pagination, versioning or auth scheme |
| `ui-conventions.md` | Frontend or mobile sources define common patterns: date formats, empty states, toasts, navigation |

Give any extra shared file the same short frontmatter as the others.
