# Reading source documents

The goal of reading is a complete inventory with exact values and precise
citations. Requirements hide in tables, diagrams, footnotes, comments and
appendices as often as in body text, so look at all of them.

## For every source

1. Register it (`specmap.py sources record`) and use its S-id from then on.
2. Get the outline first: headings, numbered sections, requirement IDs, sheet
   names, frame names. Write the inventory rows from the outline.
3. Read section by section, adding to the inventory as you go. For a long
   document, do not hold the whole text in context; work through it in parts
   and rely on the ledger in `_meta/coverage.md` to keep your place.
4. Save the extracted text to `_meta/snapshots/<S-id>.txt`. Update mode diffs
   new text against this file.

Cite the most precise location the format offers, and use the source's own
numbering when it has one:

| Format | Citation |
|---|---|
| Numbered document | `[S1 §4.3]` |
| Document with requirement IDs | `[S1 FR-031]` |
| PDF without numbering | `[S2 p.12]` |
| Unnumbered headings | `[S3 "Refund policy"]` |
| Spreadsheet | `[S4 sheet Rules row 14]` |
| Confluence page | `[S5 "Cancellation" > "Fees"]` |
| Jira issue | `[S6 PAY-142]` |
| Figma | `[S7 frame Cart/Empty]` |
| OpenAPI or other schema | `[S8 POST /orders]` |

## By format

**Markdown and plain text.** Read directly. The snapshot is a copy.

**PDF.** Extract with `pdftotext -layout file.pdf out.txt`, which keeps table
columns aligned. If the text comes back empty or garbled the PDF is scanned:
view the pages as images or run OCR, and tell the user the extraction is less
reliable. Whatever the text says, look at any page that holds a flow diagram,
state diagram, wireframe or complex table; flows are often drawn and never
written out.

**Word (.docx).** `pandoc file.docx -t gfm -o out.md` keeps headings and
tables. Add `--track-changes=all` to see pending tracked changes and comments;
unresolved ones are often open questions the authors already know about, so
record them as open questions and say which version of the text you used.
Embedded images live in `word/media/` inside the file (it is a zip); view the
ones that are diagrams or wireframes.

**Excel and CSV.** Read every sheet, including hidden ones. Write the
snapshot as one line per row, prefixed with the row number, under a line
naming the sheet, so a later diff shows exactly which rows changed. Requirement
matrices usually have an ID column: keep those IDs and cite them. Watch for
merged header cells and for meaning carried by cell colour or by a status
column ("Phase 2", "Dropped"); rows marked dropped or deferred belong under
`Scope: Out`, not in the rules.

**Confluence and Jira.** Use the connected Atlassian tools. For a Confluence
page, fetch it and its child pages, and record the page ID and version number
as the source version. For Jira, epics and stories can be requirement sources:
cite issue keys, and read acceptance criteria and comments, since decisions
often land in comments. Record the retrieval date as the version when no
version number exists.

**Figma.** Use the connected Figma tools: list frames first, then pull detail
and screenshots for the frames in scope. Capture screens, the states shown for
each, exact labels and messages, and the navigation between frames. A design
shows what is on screen, not why; do not infer a business rule from a layout.
What a design leaves unstated (what the disabled button waits for, the maximum
length of a field) is an open question.

**Images and screenshots.** View them. Treat them like Figma frames.

**API definitions and schemas** (OpenAPI, GraphQL schema, Postman collection,
SQL DDL, `.proto`, `.feature` files). These are precise sources for a backend:
take endpoints, fields, types, enums and error codes from them exactly. When a
schema and a prose document disagree, that is a conflict to flag.

**Slides and HTML.** Convert to text with pandoc or read directly, and view
slides that are mostly visual.

## When a source cannot be read

Say so before building: name the source, what failed, and what would fix it
(connect the connector, export the page as PDF or Word, supply a text version
of a scan). Continue with the rest only if the user agrees or is not there to
ask, and in that case list the unread source in `_meta/coverage.md` with the
note `not read: <reason>` and repeat it in the hand-over.

## When sources overlap

Several documents often describe the same feature: a PRD, a design file and an
API spec. Merge them into one feature document and cite each rule to the
source it came from.

- The same rule stated identically in two places: cite both.
- Different levels of detail: use the detailed one, cite both.
- Disagreement: an open question of type `conflict`, unless the user has said
  which source takes precedence.
- A newer version of the same document supplied alongside the older one: ask
  which is current. If the user is not there to ask, use the newer one, register
  only it as a source, and note the choice in `_meta/changelog.md`.
