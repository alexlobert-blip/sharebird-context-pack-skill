# Context Pack Rubric

Reference for SKILL.md. The inline rubric in SKILL.md is the canonical
runtime version (Cowork-compatible). This file is the long-form for
environments with file access.

## What a pack IS

A pack is a small artifact:

- 6 columns on the index XLSX row
- A `README.md` carrying the interpretation layer (3-5 paragraphs)
- A `sources.md` linking to the approved corpus (5-15 links typical)
- An `interviews/` folder with dated session files + a rolling
  `notes.md`

That's it. A pack is NOT:

- A re-author of the source docs
- A long-form positioning document
- A messaging deck
- A customer-story library
- A product documentation index

Those things live in the linked corpus. The pack points at them.

## Interpretation layer rubric

The `README.md`'s interpretation layer answers four questions in 2-4
short paragraphs:

1. **When to use this pack** — which deal moments, personas, segments
2. **What's explicitly out of scope** — name what this pack does NOT
   cover; point to other packs that do
3. **The speakable positioning sentence** — one sentence the rep can
   say out loud in 30 seconds
4. **What to be careful about** — the edge cases / approval boundaries

Good interpretation layer:

> "Use when the CISO or Legal joins a deal in a regulated industry
> (health-tech, financial services, insurance). Out of scope: FedRAMP
> workflows (we don't have it), EU-specific GDPR (separate EU pack).
> Speakable sentence: 'Customer data is never used to train shared
> models; agent context is isolated per workspace.' Be careful: do not
> commit to SOC 2 Type II language without checking the latest report
> date in `//security/SOC2-current-attestation.pdf` — older than 12
> months means defer to InfoSec."

Bad interpretation layer:

> "This pack contains information about security and compliance.
> Use it when relevant."

The bad version is generic. The good version is specific, actionable,
and names what would go wrong.

## Source rubric

Links go in `sources.md` and the Approved sources column of the index.

A good source is:

- **Canonical** — the version of truth that Legal / Product / Security
  / Sales agreed to
- **Maintained** — someone owns updating it
- **Self-contained enough to read** — not a folder of 200 unsorted PDFs

Each pack typically has 5-15 sources. Fewer than 3 = the pack hasn't
been researched. More than 20 = consider splitting the pack.

Always include at least one `interviews/{date}-{persona}.md` file as a
source. That's the pack's living memory of what the expert actually
said.

## Interview rubric (Mode B)

### Why a guest interview

The expert knows things they would never have thought to write down.
The skill plays an adversarial persona to surface those things under
pressure. This is Substep 2.4 of Gray's playbook, calibrated against
her own experience.

### Setup

Before starting:

- The pack must exist in the index (Mode A first if not)
- The expert is in the room or available async
- One persona picked (don't mix)
- A short scope statement: "We're trying to surface {what} for this
  pack"

### During (live)

- One question per round. Tight, specific, in persona voice
- Capture the expert's answer verbatim. Do not paraphrase
- 6-10 rounds is the target
- Push back when the answer is polished — the depth lives under the
  polish
- If the expert pushes back ("that's not how this works"), let them
  reframe; persona-coherence comes second to surfacing what's actually
  true

### During (async)

- Run the transcript through `scripts/ingest_inputs.py`
- Identify 6-10 high-signal moments — specific numbers, named
  workflows, exceptions, what the expert would NOT say
- Format as Q&A pairs in the adversarial persona's voice (the question)
  + the expert's actual quote (the answer)
- Flag gaps: questions the persona would have asked but the transcript
  doesn't answer

### After

- Write the dated interview file to `interviews/{YYYY-MM-DD}-{persona-slug}.md`
- Update `notes.md` with new insights (rolling)
- Propose updates to `README.md`'s interpretation layer
- Show the proposed README diff to the PMM. They edit before commit
- Update the index row (Approved sources, Interpretation layer,
  Last reviewed)

### Common mistakes

- **Letting the LLM write the answer.** The expert's words are the
  point. The LLM plays the persona; the expert provides the answer
- **Skipping the synthesis pass.** Raw Q&A is not yet a pack update;
  someone has to translate it into the interpretation layer
- **Multiple personas in one session.** Pick one. Run a second session
  with a different persona if needed
- **Bumping Last reviewed without a real review.** Lying with dates is
  worse than not having a date

## Maintenance rubric (Mode C)

Every-2-weeks cadence is the default per Substep 2.6. The user can
override.

### Stale-pack actions

When a pack is stale, four options:

1. **Bump only** — nothing's changed; the pack is still accurate
2. **Refresh in place** — paste new sources or insights; update README
   and index
3. **Re-interview** — significant change happened; run a Mode B session
4. **Retire** — the pack is no longer relevant; archive the folder

The PMM judges per pack. Stale ≠ broken; sometimes "nothing changed" is
the right answer.

### When to retire

- The pack hasn't been touched in 90+ days AND nobody can name a
  recent use
- The domain has been absorbed into another pack
- The product surface this pack covered has been deprecated
- No owner

### Scheduling the next scan

Tell the PMM the next scheduled scan date. Suggest they put it on the
calendar. The maintenance heartbeat only works if it actually happens.

## Calibration anchor

Gray Hardell's Phase 2 from the Sharebird playbook is the calibration
anchor:

- Substep 2.1 — start with the foundational PMM assets (these are the
  default 8 packs)
- Substep 2.2 — add the business-model and deal-context layers
- Substep 2.3 — encode the interpretation layer (this is the README's
  job)
- Substep 2.4 — use synthetic / adversarial persona interviews to
  surface tacit knowledge
- Substep 2.6 — treat maintenance as an ongoing rhythm

If a pack feels off, re-read Phase 2 — usually the answer is there.
