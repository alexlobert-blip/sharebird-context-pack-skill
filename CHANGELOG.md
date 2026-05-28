# Changelog

All notable changes to the `sharebird-context-pack` skill.

## v0.1.0 — 2026-05-28

Initial release.

- 3 conversational modes: Setup (Mode A), Guest interview (Mode B), Maintenance (Mode C)
- Guest interview supports both live (PMM types as expert speaks) and async (PMM uploads transcript) flows
- 6 adversarial personas in the library (`references/personas.md`): Skeptical CISO, Aggressive CFO, Rookie SDR, Industry analyst, End-user practitioner, Skeptical buying-committee member
- Custom persona support (one-sentence role + worldview)
- 3 self-contained scripts:
  - `scaffold_pack_folder.py` — creates on-disk `{root}/packs/{pack-slug}/{README, sources, interviews/}`
  - `update_pack_index.py` — CRUD on index.xlsx (creates with Sharebird brand chrome on first call)
  - `stale_packs.py` — scan for packs > N days stale (default 14)
- Vendored extractors from sharebird-launch-brief / unicorn-canvas: `extract_artifact_text.py`, `fetch_google_doc.py`, `fetch_google_sheet.py`, `ingest_inputs.py` (file ingest for async transcript mode)
- Bundled `templates/pack-index-blank.xlsx` (chrome only) and `templates/pack-index-worked-example.xlsx` (3 mock packs)
- Inline rubric in SKILL.md (Cowork-compatible) + long-form `references/rubric.md`
- Interview rubric: 6-10 rounds, one persona per session, verbatim capture, push back on polished answers
- Synthesis rubric: don't put words in the expert's mouth, interpretation layer from interview not LLM knowledge
- Maintenance rubric: bump dates honestly, retire dead packs, schedule next scan
- End-to-end smoke test exercises scaffold + update + stale + bump round-trip
- Makefile: `validate`, `plugin`, `install`, `smoke`, `smoke-all`, `clean`
- Handoff lines for chaining: Mode A → Mode B (interview your first pack), Mode B → Mode B (next gap), Mode C → Mode B (re-interview stale pack)
- Documented companion connection to `sharebird-question-mining` (themes tagged "AI / context pack" feed straight into Mode A)
