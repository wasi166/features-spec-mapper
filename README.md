# feature-spec-mapper

An agent skill that reads a project's requirement documents once and turns them into a **spec map**: one small markdown document per feature or flow, plus an index that tells an agent which document to open.

When a ticket comes in, the agent reads the index and one feature document. It does not read the whole PRD again.

It works with Claude Code and any other agent that loads `SKILL.md` skill folders.

```mermaid
flowchart TB
    subgraph SRC["Requirement documents"]
        P["PRD.pdf"]
        A["API notes.docx"]
        X["rules.xlsx"]
        C["Confluence, Jira, Figma"]
    end
    SK(["feature-spec-mapper<br/>build once, update on change"])
    subgraph MAP["Spec map: docs/specs/"]
        IDX["INDEX.md<br/>routing index"]
        F1["account-sign-in-otp.md"]
        F2["booking-apply-promo.md"]
        F3["booking-cancel.md"]
        F4["... one file per feature"]
        IDX -->|"one match"| F2
    end
    SRC --> SK --> MAP
    T["Ticket<br/>Promo code accepts expired vouchers"] --> IDX
    F2 --> AG["Agent works the ticket<br/>with one small document"]
```

## The problem it solves

Requirements arrive as a few large documents: a PRD, an API spec, a rules spreadsheet, some design pages. Every ticket touches a small part of them, but an agent that needs the business rules has two bad options:

- **Read everything.** Correct, but it pays for the whole requirement set on every ticket, and large sets do not fit in the context window next to the code.
- **Search and read fragments.** Cheap, but a rule that lives in another section or another file is easy to miss.

A spec map removes the choice. The splitting is done once, carefully, with every source section accounted for. After that each ticket costs one index read and one document.

## What you get

```
docs/specs/
├── INDEX.md                  the only file read before choosing a document
├── index.json                the same data for scripts and pipelines
├── features/
│   ├── account/
│   │   ├── account-sign-in-otp.md
│   │   └── account-manage-addresses.md
│   └── booking/
│       ├── booking-create.md
│       ├── booking-apply-promo.md
│       └── booking-cancel.md
├── _shared/                  rules several features rely on, glossary, data model
└── _meta/                    source registry, coverage ledger, changelog, helper script
```

Each feature document is self-contained and follows one format:

- **Frontmatter** with an ID, a one-line summary and the keywords a ticket would use. The index is generated from it.
- **Flow** as numbered steps, with alternate and error flows.
- **Business rules**, one per line, numbered (`BR-1`, `BR-2`) and each cited to its source (`[S1 §4.3]`).
- **Platform notes** for what differs between backend, web and mobile.
- **Open questions** for every gap, ambiguity and contradiction found in the sources.

A complete map built from three sample documents (a PDF, a Word file and an Excel sheet) is in [`examples/parcelo`](examples/parcelo). Start with its [`INDEX.md`](examples/parcelo/docs/specs/INDEX.md), then open one document such as [`booking-apply-promo.md`](examples/parcelo/docs/specs/features/booking/booking-apply-promo.md).

### How one ticket is routed

```mermaid
sequenceDiagram
    participant T as Ticket
    participant A as Agent
    participant I as INDEX.md
    participant F as One feature document
    T->>A: Promo code accepts expired vouchers
    A->>I: read the index
    I-->>A: keywords match booking-apply-promo
    A->>F: read features/booking/booking-apply-promo.md
    F-->>A: flow, rules BR-1 to BR-5, open questions
    Note over A: implements against numbered rules
```

The skill works on any kind of project. It reads the documents, decides whether they describe a backend, a web front end, a mobile app, an admin tool, a data pipeline, a CLI or a mix, and slices accordingly: by use case for a backend, by user flow for an app, by pipeline for data work.

## Why splitting once saves tokens later

The saving comes from one fact: **the cost of the requirements stops scaling with the number of tickets.**

- Without a map, an agent that re-reads the requirements pays their full size on every ticket.
- With a map, you pay to build it once. After that a ticket reads the index and one feature document, which stays a few thousand tokens however large the requirements are.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/per-ticket-tokens-dark.svg">
  <img alt="Bar chart of spec tokens loaded for one ticket: 150,000 when re-reading all requirements, about 3,170 with a spec map." src="docs/img/per-ticket-tokens-light.svg">
</picture>

Over many tickets the two approaches separate quickly:

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/img/cumulative-tokens-dark.svg">
  <img alt="Line chart of cumulative tokens over 50 tickets. Re-reading all requirements reaches 7.5 million tokens. The spec map starts at 0.6 million for the one-off build and reaches 0.76 million. The lines cross before ticket 5." src="docs/img/cumulative-tokens-light.svg">
</picture>

### The arithmetic

| Symbol | Meaning |
|---|---|
| `R` | tokens in the requirement documents |
| `t` | tokens of spec read per ticket with a map (index + one feature document) |
| `B` | one-off cost of building the map |

- Re-reading everything for `n` tickets costs `n × R`.
- A spec map costs `B + n × t`.
- The map pays for itself after `B / (R − t)` tickets.

Because `t` is tiny next to `R`, break-even is close to `B / R`. If building the map costs about as much as four full reads of the requirements, **it has paid for itself by the fifth ticket**, whatever the project size.

| Requirements | Features | Spec read per ticket | Less context per ticket | Pays for itself by |
|---:|---:|---:|---:|---|
| 20,000 tokens | 20 | 3,140 | 84% | ticket 5 |
| 60,000 tokens | 50 | 5,600 | 91% | ticket 5 |
| 150,000 tokens | 120 | 3,170 | 98% | ticket 5 |
| 400,000 tokens | 300 | 4,340 | 99% | ticket 5 |

The per-ticket figure drops between 50 and 120 features because above 60 features the index becomes two-level: the agent reads a short list of areas, then the index of one area. That keeps the index read small no matter how many features there are.

### What is measured and what is assumed

These figures are a model, not a benchmark, so here is where each number comes from:

- **Measured** on the example in this repository: the size of the index. Its header with the routing instructions is about 365 tokens and each feature row about 78 tokens.
- **Assumed**: an average feature document of 1,000 tokens, and a build cost of four full reads of the requirements (read twice, write the map, validate).
- **Baseline**: an agent that reads all the requirements for each ticket. If your agent already reads less than that, your saving in tokens is smaller, and what the map adds is that the part it reads is complete.
- **Small projects do not save tokens.** The example here has only about 2,100 tokens of sources, and a ticket against its map reads about 2,400. The gain starts when the requirements are much larger than one feature document.
- **Prompt caching** lowers the price of re-reading the same documents, but not the space they take in the context window.

[`docs/token_model.py`](docs/token_model.py) holds the model. Change the constants to your own numbers and rerun it. When the skill builds a real map it prints the real figures for that project: index size, average document size, the whole map and the size of the sources.

### What else you get

- **It fits.** 400,000 tokens of requirements do not fit in most context windows at all. A 4,000-token slice leaves the window for the code.
- **Nothing is dropped silently.** A coverage ledger lists every source section and where it went.
- **Rules are citable.** Plans, commits and reviews can point at `booking-cancel#BR-2`.
- **Gaps surface early.** Contradictions between documents are flagged as open questions instead of being resolved by guesswork during a ticket.
- **Changes stay cheap.** When a source changes, only the feature documents that cite the changed sections are touched.

## Install

### Ask your agent

Paste this to your agent:

> Install the skill from https://github.com/wasi166/features-spec-mapper

The section below tells the agent exactly what to do.

### Instructions for agents

The repository root **is** the skill folder (`SKILL.md` is at the top level). To install it:

1. Clone the repository into the skills directory. The repository is called `features-spec-mapper`, but the skill folder must be named `feature-spec-mapper` (no extra `s`), as in the commands below.

   Personal install for Claude Code on macOS or Linux (available in every project):

   ```bash
   git clone https://github.com/wasi166/features-spec-mapper.git ~/.claude/skills/feature-spec-mapper
   ```

   Personal install for Claude Code on Windows (PowerShell):

   ```powershell
   git clone https://github.com/wasi166/features-spec-mapper.git "$env:USERPROFILE\.claude\skills\feature-spec-mapper"
   ```

   Project install (only this repository; run from the project root):

   ```bash
   git clone https://github.com/wasi166/features-spec-mapper.git .claude/skills/feature-spec-mapper
   ```

   For another agent, clone into that agent's own skills directory instead, or use the skills CLI below, which finds the directory for you.

2. If the target folder already exists, do not overwrite it. Run `git -C <that folder> pull` to update it, or ask the user.

3. Check the install by validating the bundled example (needs Python 3, no packages):

   ```bash
   python3 ~/.claude/skills/feature-spec-mapper/scripts/specmap.py validate ~/.claude/skills/feature-spec-mapper/examples/parcelo/docs/specs
   ```

   The last line should read `15 features, 4 shared docs: 0 errors, 0 warnings`. On Windows use `python` if `python3` is not found.

4. Tell the user the skill is installed and that a new session may be needed before it appears in the skill list.

There is nothing to build and nothing to configure.

### Other ways to install

**Skills CLI** (Claude Code, Codex, Cursor and other agents; needs Node.js):

```bash
npx skills add wasi166/features-spec-mapper -g -y
```

Add `-a claude-code` (or another agent ID) to target one agent. Leave out `-g` to install into the current project only.

**Claude Code plugin:**

```bash
claude plugin marketplace add wasi166/features-spec-mapper
claude plugin install feature-spec-mapper@wasi166-skills
```

### Update

```bash
git -C ~/.claude/skills/feature-spec-mapper pull
```

## Use

Once installed, ask in plain words. For example:

- "Here are the PRD, the API spec and the rules sheet for this project. Break them into feature specs under `docs/specs`."
- "The PRD changed. Update the spec map."
- "Which spec covers this ticket: *Users are locked out after 3 wrong codes instead of 5*?"

In Claude Code you can also run `/feature-spec-mapper`.

The skill has three modes:

| Mode | When | What happens |
|---|---|---|
| **Build** | You have requirement documents and no map | Registers the sources, detects the project type, inventories every requirement, proposes the feature list, writes the documents, builds and validates the index |
| **Update** | A source changed, a new one arrived, or a question was answered | Diffs the sources, edits only the affected documents, keeps every ID and rule number, logs the change |
| **Route** | You have a ticket and a map | Reads the index, opens one document, reports the rules and open questions that bear on the ticket |

It reads markdown, text, PDF, Word and Excel directly, and Confluence, Jira and Figma through the agent's connectors when they are connected.

### Wire it into your ticket workflow

Point your workflow at the directory and give it the routing rule. A ready block for `CLAUDE.md` or an agent prompt is in [`assets/routing-snippet.md`](assets/routing-snippet.md). The short version:

```markdown
Business rules live in `docs/specs/`. For any ticket: read `docs/specs/INDEX.md`,
pick the one matching feature document, and read only that document.
```

A scripted pipeline can shortlist documents with no model call:

```bash
python3 docs/specs/_meta/specmap.py route docs/specs "Promo code accepts expired vouchers" --json --top 3
```

## What makes the output trustworthy

- **Every rule is cited.** A rule that cannot be traced to a source section does not go in.
- **Values are copied exactly.** Limits, timeouts, status names, error codes and user-facing messages are never paraphrased.
- **Nothing is invented.** Where the sources are silent, the skill raises an open question. It does not fill the gap from general knowledge.
- **Conflicts are not resolved for you.** When two documents disagree, both versions are recorded and the rule is marked `CONFLICT` until someone decides.
- **IDs are permanent.** Feature IDs and rule numbers never change or get reused, so tickets and commits that cite them stay valid after updates.
- **The map is checked by a script.** `specmap.py validate` fails on broken links, duplicate rule numbers, uncited sources, missing sections and an out-of-date index.

## The helper script

[`scripts/specmap.py`](scripts/specmap.py) does the mechanical work so it is identical on every run. Python 3, standard library only. The skill copies it into each map at `_meta/specmap.py`, so the map keeps working without the skill.

| Command | Does |
|---|---|
| `specmap.py sources record <root> <files>` | Registers source documents and stores their hashes |
| `specmap.py sources status <root>` | Shows which sources are new, changed or missing, and which documents cite them |
| `specmap.py sources diff <root> S1 new.txt` | Diffs a source's saved text against a new extraction |
| `specmap.py build <root>` | Generates `INDEX.md`, `index.json` and the rollups, and prints token figures |
| `specmap.py validate <root> [--strict]` | Checks the whole map; exit code 1 on errors, so it can run in CI |
| `specmap.py route <root> "<ticket text>"` | Ranks feature documents against a ticket |

## Requirements

- Python 3 for the helper script. Without it the skill still works and writes the index by hand, unvalidated.
- `pdftotext` and `pandoc`, or equivalents the agent has, for PDF and Word sources.

## Repository layout

```
SKILL.md                    instructions the agent follows
references/                 format, project types, reading sources, update mode
assets/routing-snippet.md   block to paste into a ticket workflow
scripts/specmap.py          sources, build, validate, route
examples/parcelo/           three sample requirement documents and the map built from them
docs/                       token model and the charts in this README
.claude-plugin/             manifests for installing as a Claude Code plugin
```

## License

[MIT](LICENSE)
