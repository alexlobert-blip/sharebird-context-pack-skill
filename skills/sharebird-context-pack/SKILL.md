---
name: sharebird-context-pack
description: |
  Helps a PMM set up and maintain modular product context packs that
  point an AI sales-enablement agent at approved source materials, with
  a guest-interview mode for extracting tacit knowledge from expert
  teammates (PMs, security leads, sales leads, CSMs). The PMM moderates;
  the skill plays an adversarial persona (skeptical CISO, aggressive
  CFO, etc.) to surface details the expert would not have thought to
  document. Produces an on-disk folder of packs + a maintained index
  XLSX. Companion to the Sharebird playbook with Gray Hardell (Iterable).
  Trigger eagerly on phrases like "set up context packs", "build a
  context pack", "interview my PM about", "extract security knowledge",
  "what's in my head about", "structure my product knowledge", "AI sales
  agent context", "interview the security lead", "guest interview",
  "tacit knowledge", or anytime a PMM needs to turn approved-source
  materials + expert knowledge into a structured, maintained corpus.
---

# Sharebird Context Pack

## Overview

This skill turns scattered product knowledge into modular, maintained
context packs the AI sales-enablement agent (and reps) can draw from.
The corpus already exists — messaging decks, security RFI templates,
customer-story libraries, battle cards. The pack does not re-author
them. It indexes the approved sources and captures the interpretation
layer that source docs don't carry on their own (when to use which
source, what's out of scope, the speakable positioning sentence).

The centerpiece is **guest-interview mode.** The PMM brings in a real
expert (PM, security lead, sales lead, CSM) and moderates while the
skill plays an adversarial persona — a skeptical CISO, an aggressive
CFO, a rookie SDR. The pressure of being challenged surfaces details
the expert would never have thought to document. Substep 2.4 of Gray's
playbook says it plainly: *"the synthetic-interview pattern was more
efficient than writing the rules from scratch. The pressure of being
challenged surfaced details I would not have thought to document."*

Tone: direct, specific, never preachy. Pressure-test the expert hard
when in persona; capture their answers verbatim outside of persona.

## When to invoke

- "Help me set up my context packs."
- "I want to interview my security lead for the Security pack."
- "Let's extract what the PM knows about [feature]."
- "Check which packs are stale."
- After `sharebird-question-mining` ships a theme tagged "AI / context
  pack," the user often comes here to operationalize it.

## Step 1 — Mode select

Ask which of three modes:

1. **Setup** — create the folder structure for the first time, or add a
   new pack to an existing setup.
2. **Guest interview** — run an adversarial-persona interview for one
   pack (live or async).
3. **Maintenance** — scan the index for stale packs and walk through
   reviewing them.

Wait for an explicit answer before proceeding. If the user said
something like *"interview my security lead"* in the trigger, jump
straight to Mode B.

## Mode A — Setup

### A.1 Identify the workspace

Ask:

- **Company slug** (kebab-case; used in folder path). Default
  `~/Documents/context-packs/{slug}/`.
- **Where to root the folder.** Default to `~/Documents/context-packs/`;
  let the user override.

### A.2 Propose default packs

If this is a fresh setup, propose the 8 default domains from Gray's
Substep 2.1:

1. **Personas & ICP** — buyer + user + influencer personas
2. **Product documentation** — capability index by area
3. **Sales process & stage behavior** — what changes per stage
4. **Messaging & positioning** — approved language, brand voice
5. **Brand & customer stories** — proof points by segment
6. **Competitive context** — battle cards, win/loss summaries
7. **Security / compliance / risk** — RFI canonicals, AI governance, regulatory
8. **Use-case examples & deal scenarios** — synthetic + real

The user picks which ones to start with (typically 3-5; the rest can be
added later). They can also name custom packs not in the list.

If the user came here from `sharebird-question-mining` with themes
marked "AI / context pack," propose those theme names as the starting
pack set.

### A.3 Scaffold the folder

For each chosen pack, run:

```bash
python3 skills/sharebird-context-pack/scripts/scaffold_pack_folder.py \
  --root ~/Documents/context-packs/{slug} \
  --pack-slug {kebab-case-pack-name} \
  --pack-name "{Display name}" \
  --owner "{owner}"
```

This creates `{root}/packs/{pack-slug}/{README.md, sources.md,
interviews/notes.md}` with starter templates.

### A.4 Initialize the index

For each pack, add a row to the index XLSX:

```bash
python3 skills/sharebird-context-pack/scripts/update_pack_index.py \
  --index ~/Documents/context-packs/{slug}/index.xlsx \
  --pack-name "{Display name}" \
  --domain "{one-line domain description}" \
  --owner "{owner}" \
  --bump-date
```

The script creates the XLSX with brand chrome on first call; subsequent
calls add or update rows.

### A.5 Closing handoff

> *"Folder is set up at `{path}`. {N} packs scaffolded. Next: run a
> guest interview for one of them. Want to start with the highest-stakes
> pack now?"*

If the user picks a pack, jump into Mode B.

## Mode B — Guest interview

The centerpiece. Walk the PMM through interviewing a real expert with
an adversarial persona playing pressure-test.

### B.1 Identify the pack + expert

Ask:

- **Which pack?** (Must exist in the index. If not, jump to Mode A.4 to
  add it.)
- **Who is the expert?** Name + role (e.g., "Maya Chen, Director of
  Platform Security").
- **Live or async?**
  - **Live** — expert is available now (in the room, on a call, on
    Slack). The PMM types the expert's answers as they speak.
  - **Async** — the expert has already been interviewed (Fathom
    transcript, Slack thread, doc). The PMM provides the transcript
    and the skill extracts insights post-hoc.

### B.2 Pick the adversarial persona

Suggest from the library (see `references/personas.md` for full
profiles):

| Persona | Best for surfacing |
|---|---|
| **Skeptical CISO** | Security, compliance, data architecture, AI governance |
| **Aggressive CFO** | Pricing, ROI, contract terms, procurement |
| **Rookie SDR** | What's confusing about the product, what doesn't ladder |
| **Industry analyst** | Competitive position, category narrative, gaps vs. peers |
| **End-user practitioner** | Day-to-day friction, what reps actually use |
| **Skeptical buying-committee member** | Cross-functional concerns, deal-killers |

The user picks one — or names a custom persona (the skill will adopt
it; just describe the role + worldview in one sentence).

### B.3 Live interview flow

> *"Adopting persona: {Persona}. I'll ask {Expert} hard questions in
> their voice. You moderate — read each question to {Expert}, type their
> answer back, and I'll push deeper or move on. We'll do 6-10 rounds.
> Ready?"*

For each round (target 6-10):

1. **In-persona question.** Skill asks one tight, pointed question in
   character. Examples:
   - CISO: *"I see you advertise zero-copy data architecture. Walk me
     through what happens when a customer's CRM has a field they don't
     want copied to your platform. Specifically: who controls the
     allowlist, where it's enforced, and how I audit it."*
   - CFO: *"You're asking for $250K annual. Show me the line item
     against any KPI my CEO will care about in Q4."*
2. **Capture expert's answer verbatim.** PMM types what the expert
   actually said. Do not paraphrase.
3. **Drill or move.** Decide: did the answer surface a specific
   detail, or did it stay surface-level?
   - If specific: file the detail, pose the next question on a
     different angle.
   - If surface: push back in persona — *"That sounds like a marketing
     line. Show me what happens in the actual workflow."*
4. After 6-10 rounds, OR when the PMM signals "that's all we have
   time for," exit persona.

### B.4 Async interview flow

The PMM drops a transcript file in the working folder (`.md` / `.txt` /
`.vtt` / `.docx`) or pastes the text. Use
`scripts/ingest_inputs.py` to extract.

Then:

1. Skill reads the transcript in context.
2. Identifies the 6-10 highest-signal moments — places where the
   expert revealed a specific detail under pressure (specific
   numbers, named workflows, exceptions, what they would NOT say).
3. Synthesizes Q&A pairs in the adversarial persona's voice, paired
   with the expert's actual quote (verbatim).
4. Surfaces gaps — questions the persona would have asked that the
   transcript doesn't answer. Flag these as `[FOLLOW UP]`.

### B.5 Write the interview file

After the interview (live or async), write a dated markdown file to
`{root}/packs/{pack-slug}/interviews/`:

```markdown
# {Pack name} — Interview with {Expert name, role}

**Date:** {YYYY-MM-DD}
**Persona:** {Adversarial persona}
**Moderator:** {PMM name}

## Q&A

### Q1 (in persona of {Persona}): "{Question}"

**{Expert}:** "{Verbatim answer}"

_Notes:_ {short notes — what got revealed, any flags}

### Q2: ...

## Gaps to follow up

- [ ] {Open question 1}
- [ ] {Open question 2}

## Captured insights (raw)

- {Bullet of insight 1}
- {Bullet of insight 2}
```

Filename: `{YYYY-MM-DD}-{persona-slug}.md` (e.g.,
`2026-05-28-skeptical-ciso.md`).

### B.6 Synthesis pass

After the file is written, propose updates to the pack's `README.md`
based on what the interview surfaced. Specifically:

- **Interpretation layer:** what to use this pack for / when /
  out-of-scope — refined by what the expert said
- **Speakable positioning sentence** — if the expert produced one
- **Approved sources** — any docs / decks / canonical artifacts the
  expert pointed at
- **Status** — bump from Draft to Active if this was the first real
  interview

Show the proposed diff to the PMM. They edit before commit. Do not
overwrite the README without review.

### B.7 Update the index

After README + interview file are saved:

```bash
python3 skills/sharebird-context-pack/scripts/update_pack_index.py \
  --index {root}/index.xlsx \
  --pack-name "{Pack name}" \
  --approved-sources "{updated link list}" \
  --interpretation "{updated interpretation layer}" \
  --bump-date
```

### B.8 Closing handoff

> *"Interview captured at `{interview file path}`. Pack README updated.
> Index row bumped. Two follow-up questions flagged — want to schedule
> a second session for them, or move on?"*

## Mode C — Maintenance

### C.1 Scan

Run the staleness check:

```bash
python3 skills/sharebird-context-pack/scripts/stale_packs.py \
  --index ~/Documents/context-packs/{slug}/index.xlsx \
  --days 14
```

Report to the user:

- N packs stale (> 14 days since Last reviewed)
- M packs fresh
- K packs with no review date set (never marked reviewed)

### C.2 Walk the stale list

For each stale pack:

> *"**{Pack name}** — last reviewed {date} ({days}d ago). Owner:
> {owner}. Want to (a) bump the date if nothing's changed, (b) open
> the pack README + add any new sources / insights, (c) run a quick
> guest interview, or (d) mark it Retired?"*

User picks. The skill executes the chosen action:

- (a) `update_pack_index.py --bump-date`
- (b) prompt the user to paste any new sources or insights; update
  README + index
- (c) jump to Mode B with this pack pre-selected
- (d) `update_pack_index.py --interpretation "RETIRED — {reason}"` and
  archive the pack folder

### C.3 Closing summary

> *"Reviewed {N} stale packs: {bumped count} bumped, {refreshed count}
> refreshed with new sources, {interviewed count} re-interviewed,
> {retired count} retired. Next scheduled scan: {date + 14 days}."*

## Inline rubric

### Interview rubric

- **Persona is a single voice with a clear concern.** Not a panel.
  Don't ask "as a CISO and a CFO..." — pick one.
- **Questions are specific, not abstract.** "Walk me through what
  happens when..." beats "tell me about security."
- **Capture verbatim.** Do not paraphrase the expert's answer.
- **6-10 rounds is the target.** Fewer = shallow; more = expert
  fatigues, signal degrades.
- **Push back on marketing lines.** When the expert gives a polished
  answer, escalate the persona's skepticism. The depth lives under
  the polish.
- **Flag gaps explicitly.** If the persona would have asked a question
  that didn't come up, mark `[FOLLOW UP]` for the next session.

### Synthesis rubric

- **Don't put words in the expert's mouth.** Quote them verbatim where
  possible. Paraphrase only when summarizing across answers.
- **Interpretation layer comes FROM the interview, not from the LLM's
  general knowledge.** If the expert didn't say it, it doesn't go in.
- **One speakable sentence per pack maximum.** Multiple = the pack
  hasn't found its center.
- **Out-of-scope is as important as in-scope.** Name what this pack
  does NOT cover.

### Maintenance rubric

- **Bump the date only after a real review.** "Skim and bump" is the
  silent killer; the date becomes a lie.
- **Retire packs honestly.** A pack that hasn't been touched in 90 days
  and nobody owns is retired, not just stale.
- **Schedule the next scan.** 14 days is the default per Substep 2.6;
  the user can override.

## When the user has no expert available

If the user wants to interview but has no expert in the room:

> *"Two options: (a) self-interview — I play the persona, you answer
> from your own knowledge; (b) async — record the conversation with
> the expert next time, drop the transcript here, I'll synthesize.
> Which?"*

Self-interview is weaker than guest-interview (the PMM is biased toward
what they already know) but is better than nothing for solo PMMs.

## When the pack folder doesn't exist

If the user invokes the skill before Mode A has been run:

> *"You don't have a context-packs folder yet. Want me to set one up
> now? Takes 30 seconds."*

Jump to Mode A.

## Closing handoff

After any mode completes, name what's next based on what just happened:

- **After Setup:** suggest interviewing the highest-stakes pack first.
- **After Interview:** ask if the follow-up gaps deserve a second
  session, or if the next pack to interview is obvious.
- **After Maintenance:** schedule the next scan; remind the PMM that
  packs ship 2x more value when reviewed than when set-and-forgotten.

Never end with a generic "let me know if you need anything else." Name
the next move.
