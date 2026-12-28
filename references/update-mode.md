# Update mode

Use this when a spec map exists and something changed: a source was edited, a
new source arrived, a source was withdrawn, or someone answered an open
question.

The aim is the smallest correct change. Tickets, code comments and other
documents point at feature IDs and rule numbers, and people may have added
notes, so an update touches only the documents the change affects and keeps
every identifier stable.

## 1. Find what changed

First refresh the map's copy of the helper from this skill
(`cp scripts/specmap.py <spec-root>/_meta/specmap.py`), then:

```bash
python3 <spec-root>/_meta/specmap.py sources status <spec-root> path/to/current/sources/*
```

| State | Meaning | Action |
|---|---|---|
| `UNCHANGED` | Same bytes as recorded | Do not read it |
| `CHANGED` | File differs | Diff it (step 2) |
| `NEW` | Not seen before | Map it (step 4) |
| `MISSING` / `NOT GIVEN` | Recorded but not supplied now | Ask whether it was withdrawn. Never deprecate features because a file is absent |
| `EXTERNAL` | Confluence, Jira, Figma | Fetch it and compare its version with the recorded one |

The command lists the feature documents that cite each changed source.
Documents not on that list are left alone. The list is per source, so the diff
in step 2 narrows it to the sections that changed.

## 2. Diff changed sources

Extract the new text the same way as before (see `reading-sources.md`), then:

```bash
python3 <spec-root>/_meta/specmap.py sources diff <spec-root> S1 /tmp/S1-new.txt
```

Sort each changed passage into one of:

- **cosmetic**: wording, formatting, typo. No document changes.
- **rule changed**: a value or condition differs.
- **rule added** or **rule removed** within an existing feature.
- **new feature**: behaviour no existing document covers.
- **feature removed**: the source drops or defers it.
- **renumbered**: section numbers shifted without content change.

If there is no snapshot for the source, re-read the whole source and compare
it against the documents that cite it.

## 3. Apply changes to affected documents

Use the section reference to find the documents (`grep -rl "S1 §4.3" <spec-root>/features`).

- **Rule changed.** Edit the rule in place, same `BR` number. Then search for
  the old value: the same document's summary, tables and flows often restate
  it, and so may other documents (`grep -rn "<old value>" <spec-root>`).
- **Changed value now disagrees with another source.** A rule often cites two
  sources. If only one of them changed, they now conflict: write the rule as
  `CONFLICT, see OQ-n` and raise the question, unless the user has said which
  source wins. Do not overwrite the value because one document moved.
- **Rule added.** Give it the next unused number in that document. Never
  renumber existing rules.
- **Rule removed.** Delete the line. The number is retired, not reused. The
  document describes current requirements only; history goes in the changelog.
- **Question answered.** Delete the `OQ` line and write the answer as a rule
  or flow step with its source.
- **New open question.** Next unused `OQ` number.
- **Renumbered sections.** Refresh the references in the affected documents.
- **Feature removed.** Set `status: deprecated`, add `superseded_by` if
  something replaces it, and add a `## Deprecation` section giving the reason
  and source. Keep the file so existing references still resolve.
- **Feature grew past the size limit.** Split it. The original ID stays with
  the part that keeps the original goal; the split-off part gets a new ID, and
  each lists the other under `related`.
- Set `updated` to today on every document whose content changed, and on no
  other.
- Leave `## Team notes` exactly as it is.

## 4. Map new sources

Run the build steps for the new source only: register it, snapshot it, add its
rows to `_meta/coverage.md`. For each requirement, check first whether an
existing feature owns it and extend that document. Create a new document only
for behaviour that fails the ticket test against every existing feature. A new
source that restates existing rules adds citations, not documents; one that
contradicts them adds `conflict` questions.

## 5. Record answers given outside the sources

When the user or a stakeholder answers an open question in conversation, the
answer needs a source like any other rule:

1. Append it to `_meta/decisions.md` with a number, the date, who decided and
   the decision:
   `- **D-3** (2026-12-28, Sara, product owner) - Each customer may use a coupon code once.`
2. Register the log as a source, and again each time it gains an entry:
   `specmap.py sources record <spec-root> <spec-root>/_meta/decisions.md`
3. Cite it like any other source, for example `[S7 D-3]`, and resolve the
   question.

Tell the user the decision should also go back into the requirement documents,
or the next person reading them will meet the same gap.

## 6. Close the update

1. Update `_meta/coverage.md` rows for changed, new and removed sections.
2. Replace the snapshots of changed sources and re-record them:
   `specmap.py sources record <spec-root> <changed files>`
3. Add an entry at the top of `_meta/changelog.md`:

   ```markdown
   ## 2026-12-28
   Sources: S1 changed (v2.1 to v2.2), S5 new.
   - changed `checkout-apply-coupon`: BR-3 cap raised from 20 to 25. [S1 §4.3]
   - added `checkout-gift-wrap`. [S5 §2]
   - deprecated `checkout-guest-order`, deferred to phase 2. [S1 §1.4]
   - resolved `auth-login-email#OQ-2`: lockout after 5 attempts. [S1 §3.2]
   - new question `booking-cancel#OQ-4` (conflict).
   ```
4. `specmap.py build <spec-root>` then `specmap.py validate <spec-root>`.
5. Run the routing check from the build workflow on new or re-keyworded
   documents.

## 7. Report

Tell the user, in this order: documents added, changed and deprecated; rules
that changed value (old and new); questions resolved and questions newly
raised; anything that needed a judgment call. If the change affects features
with work in progress, the changed rule values are what the team needs to see
first.
