# Wiring the spec map into a ticket workflow

Replace `docs/specs` with the real location of the map. Use whichever part
matches how the workflow runs.

## Instruction block for an agent

Paste into `CLAUDE.md`, a skill, a slash command or the system prompt of the
agent that works tickets:

```markdown
## Feature specs

Business rules and feature specs live in `docs/specs/`. For any ticket:

1. Read `docs/specs/INDEX.md` and nothing else in that folder yet.
2. Match the ticket to one feature document using the index's Keywords,
   Feature and Summary columns. If the ticket carries a `spec:` label or names
   a spec ID, use that document directly.
3. Read only that document. It is self-contained. Open a `depends_on`
   document or a `_shared/` file only when the ticket's change reaches into
   it.
4. Implement against the numbered business rules (`BR-n`) and refer to them
   by number in the plan, commits and pull request.
5. If the document's `Open questions` section affects the ticket, stop and
   ask before building on a guess.
6. If no document covers the ticket, say so. Do not take rules from a
   neighbouring feature.
7. Never edit files under `docs/specs/` while working a ticket. Requirement
   changes go through the feature-spec-mapper update.
```

## For a scripted pipeline

Shortlist documents with no model call, then hand the model only the winner:

```bash
python docs/specs/_meta/specmap.py route docs/specs --json --top 3 --file ticket.txt
```

The result is a ranked JSON list with `id`, `path`, `score`,
`matched_keywords` and `depends_on`. A score of 1000 means the ticket named
the spec ID. When the top two scores are close, give the model both rows from
`index.json` and let it choose, or pass both documents.

`docs/specs/index.json` holds every feature's metadata (`id`, `title`,
`area`, `summary`, `keywords`, `platforms`, `depends_on`, `path`,
`approx_tokens`, `open_questions`) for custom routing, embedding-based
retrieval or budget checks.

## Making routing exact

Put the spec ID on the ticket when it is created, as a label or a line such
as `spec: checkout-apply-coupon`. Routing then needs no matching at all.

## Keeping the map healthy in CI

```bash
python docs/specs/_meta/specmap.py validate docs/specs --strict
```

This fails the build when a feature document breaks the format, a link
between documents is broken, or the index is out of date.
