# Sharebird Context Pack Skill

A Claude Code plugin that helps a PMM set up and maintain modular
product context packs for an AI sales-enablement agent — with a
guest-interview mode that plays an adversarial persona (skeptical CISO,
aggressive CFO, rookie SDR, industry analyst, end-user practitioner) to
extract tacit knowledge from expert teammates.

Companion to the Sharebird playbook with Gray Hardell (Iterable) on
cloning PMM judgment into an AI sales-enablement agent — specifically
Phase 2, *"Codify business context and product knowledge into modular
context packs."* Operationalizes Substeps 2.1 (foundational assets),
2.3 (interpretation layer), 2.4 (adversarial persona interviews), and
2.6 (maintenance cadence).

## What you get

Three conversational modes:

| Mode | Purpose |
|---|---|
| **Setup** | Scaffold the on-disk folder structure, propose 8 default packs, initialize the index XLSX. |
| **Guest interview** | Run an adversarial-persona interview (live or async) with an expert. The PMM moderates while the skill pressure-tests in character. Captures verbatim Q&A, proposes README updates. |
| **Maintenance** | Scan the index for packs > 14 days old; walk through bump / refresh / re-interview / retire options per pack. |

On-disk shape created:

```
~/Documents/context-packs/{company-slug}/
├── index.xlsx                                # 6-col Sharebird-branded
└── packs/
    ├── personas-icp/
    │   ├── README.md                         # interpretation layer
    │   ├── sources.md                        # approved corpus links
    │   └── interviews/
    │       ├── notes.md                      # rolling capture
    │       └── 2026-05-28-skeptical-ciso.md  # per-session interview file
    ├── security-compliance/
    │   └── ...
    └── ...
```

## Install

### Via marketplace (recommended)

```
/plugin marketplace add alexlobert-blip/sharebird-context-pack-skill
/plugin install sharebird-context-pack@sharebird-context-pack-skill
```

### Local clone + install

```bash
git clone https://github.com/alexlobert-blip/sharebird-context-pack-skill.git
cd sharebird-context-pack-skill
make install
```

### Direct download

Grab the latest `.zip` from
[Releases](https://github.com/alexlobert-blip/sharebird-context-pack-skill/releases),
unpack, and install via `/plugin`.

## Use

In any Claude conversation:

- *"Set up context packs for Acme."*
- *"I want to interview my security lead for the Security pack."*
- *"Check which packs are stale."*
- *"Help me extract what the PM knows about our AI agent."*

The skill triggers and walks you through the mode.

## The guest interview

This is the centerpiece. The PMM brings in a real expert (PM, security
lead, sales lead, CSM, customer-facing role). The skill plays an
adversarial persona. The pressure of being challenged surfaces details
the expert would never have thought to document.

**Persona library** ships with 6 archetypes. Pick based on which blind
spot the pack is most likely to have:

| Persona | Best for surfacing |
|---|---|
| Skeptical CISO | Security, compliance, data architecture, AI governance |
| Aggressive CFO | Pricing, ROI, contract terms, procurement |
| Rookie SDR | What's confusing about the product, what doesn't ladder |
| Industry analyst | Competitive position, category narrative, peer gaps |
| End-user practitioner | Day-to-day friction, what reps actually use |
| Skeptical buying-committee member | Cross-functional concerns, deal-killers |

Custom personas are also supported — describe the role + worldview in
one sentence.

**Live mode:** the expert is in the room or on a call. The PMM types
the expert's answers as they speak. 6-10 rounds.

**Async mode:** the expert was interviewed previously (Fathom
transcript, Slack thread, docx). The PMM drops the transcript; the
skill extracts insights post-hoc with the persona framing applied.

In both modes, the skill writes a dated markdown file to the pack's
`interviews/` folder, proposes updates to the pack `README.md`'s
interpretation layer (which the PMM edits before commit), and bumps
the `Last reviewed` date in the index.

## Scope (v0.1)

**What's in:**
- 3 modes (Setup / Guest interview / Maintenance)
- 6 adversarial personas + custom persona support
- Live + async interview flow
- File ingest for async transcripts (md / txt / docx / pdf / vtt)
- Stale-pack scanner with bump / refresh / re-interview / retire actions
- Bundled XLSX index template + worked example
- Self-contained scripts: `scaffold_pack_folder.py`,
  `update_pack_index.py`, `stale_packs.py`

**What's out of v0.1:**
- Auto-detection of when to re-interview (would require usage analytics)
- Direct Slack / Notion / Confluence integration for sources
  (manual link curation in v0.1)
- Multi-company workspace switching from inside the skill (use
  separate roots)
- Auto-archival of retired packs (manual archive in v0.1)
- Per-industry persona variants (the 6 default personas are calibrated
  for B2B SaaS PMM work)

## Requirements

- Claude Code with `/plugin install` support
- Python 3.10+ (the bundled scripts use stdlib + `openpyxl`)
- `openpyxl` (for index XLSX manipulation)
- macOS for PDF transcript extraction (uses `textutil`). Linux/Windows
  users should convert PDF transcripts to .docx or paste excerpts.

## Files

```
sharebird-context-pack-skill/
├── .claude-plugin/
│   ├── plugin.json
│   └── marketplace.json
├── skills/
│   └── sharebird-context-pack/
│       ├── SKILL.md                          # runtime instructions
│       ├── references/
│       │   ├── personas.md                   # adversarial persona library
│       │   └── rubric.md                     # long-form rubric
│       ├── scripts/
│       │   ├── scaffold_pack_folder.py       # NEW — creates on-disk pack shape
│       │   ├── update_pack_index.py          # NEW — index XLSX CRUD
│       │   ├── stale_packs.py                # NEW — staleness scan
│       │   ├── ingest_inputs.py              # vendored file ingest wrapper
│       │   ├── extract_artifact_text.py      # vendored md/txt/docx/pdf extractor
│       │   ├── fetch_google_doc.py           # vendored
│       │   └── fetch_google_sheet.py         # vendored
│       └── templates/
│           ├── pack-index-blank.xlsx         # 6-col chrome-only template
│           └── pack-index-worked-example.xlsx
├── scripts/
│   └── smoke_scaffold_pack.py                # repo-root end-to-end smoke test
├── Makefile
├── LICENSE (MIT)
├── CHANGELOG.md
└── README.md
```

## Companion skills

Part of the Sharebird playbook companion series:

- **`sharebird-question-mining`** —
  ([repo](https://github.com/alexlobert-blip/sharebird-question-mining-skill))
  feeds themes marked "AI / context pack" directly into this skill's Mode A.
- **`sharebird-unicorn-canvas`** — messaging framework canvas
  ([repo](https://github.com/alexlobert-blip/unicorn-canvas-skill)).
- **`sharebird-competitive-audit`** — competitive report audit
  ([repo](https://github.com/alexlobert-blip/sharebird-competitive-audit-skill)).

## Authoring credit

This skill operationalizes Phase 2 of Gray Hardell's Sharebird playbook
on cloning PMM judgment into an AI sales-enablement agent. The pack
shape, the adversarial-persona interview pattern, and the maintenance
cadence all come from her framework. The bundled XLSX template is a
generic version of the `Gray-Hardell-Product-Context-Pack.xlsx`
companion file.

## License

MIT. See LICENSE.
