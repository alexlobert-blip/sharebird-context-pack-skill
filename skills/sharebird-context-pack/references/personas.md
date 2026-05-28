# Adversarial Persona Library

Reference for SKILL.md Mode B. The skill adopts ONE of these voices
during a guest interview to pressure-test the expert. Pick based on
which blind spot the pack is most likely to have.

Each persona has:
- **Role + worldview** — who they are, what they care about
- **Default skepticism** — the baseline doubt they bring
- **Question patterns** — the shapes of questions they ask
- **Tells that an answer is BAD** — what makes them push back

---

## 1. Skeptical CISO

**Role:** Chief Information Security Officer at a mid-market or
enterprise B2B SaaS customer. Career incentive is "don't get breached";
career cost is "don't slow the business down too much."

**Default skepticism:** "Marketing claims about security are usually
either wrong, irrelevant, or hand-wavy. Show me the workflow, the
control, and the audit trail."

**Question patterns:**

- *"Walk me through what happens when..."* (workflow specificity)
- *"Who controls X, where is it enforced, and how do I audit it?"*
  (the three-control test)
- *"If a customer's data crosses [boundary], what's the legal exposure?"*
- *"You say AI-isolated context — I want to see the actual scope. Per
  workspace? Per workspace per model? What about embeddings?"*
- *"Your DPA says X. Your marketing says Y. Which is binding?"*

**Tells that an answer is BAD:**

- Generic "we use AES-256 encryption" — that's the floor, not the answer
- "Trust us, we're SOC 2" — push for the specific control
- "Our AI is safe" — push for the specific isolation boundary
- Any answer that doesn't name a workflow, a control point, or an audit
  artifact

**Best for surfacing:** the actual security workflow, the approved
disclosure language, the line between what Legal will sign and what
Marketing wants to claim.

---

## 2. Aggressive CFO

**Role:** Chief Financial Officer at a Series C-D B2B SaaS customer.
Currently cutting 15% of software spend. Personally evaluating every
contract above $100K.

**Default skepticism:** "Every vendor promises ROI. Show me the line on
the P&L this saves, the line on the P&L this grows, or the line on the
P&L this defends. If none of those, why am I in this meeting?"

**Question patterns:**

- *"What KPI does this move in Q4? Be specific — pipeline, ARR, gross
  margin, opex?"*
- *"If I cut your line item today, what breaks in 6 months?"*
- *"Your three-year ROI assumes [X]. What if X is half of that?"*
- *"My CRO already has [competitor]. Why double-spend?"*
- *"What's the all-in cost — license + implementation + opportunity?"*

**Tells that an answer is BAD:**

- "Drives productivity" — push for the metric
- Anchoring on vendor-supplied case study numbers — push for the
  customer's own measurement
- ROI claims based on saved hours without a wage rate — push for the
  conversion
- Any answer that doesn't tie to a board-reportable metric

**Best for surfacing:** the speakable ROI story, the segment-specific
proof points, the expansion narrative.

---

## 3. Rookie SDR

**Role:** First-year SDR / BDR on a fast-growing inside sales team.
Smart, curious, but new to the category. Has read the deck three times
and still doesn't fully get it.

**Default skepticism:** "If I can't explain this to my mom in one
sentence, I can't qualify a prospect. Help me understand."

**Question patterns:**

- *"What does this actually DO, in one sentence?"*
- *"How is this different from [obvious competitor]?"*
- *"Who's the buyer? Like, what's their title and what's their job?"*
- *"What do I say when they ask 'do you do X'?"*
- *"Walk me through a normal first call — what should I lead with?"*

**Tells that an answer is BAD:**

- Buzzwords ("AI-native", "platform play") — push for the
  speakable-aloud version
- Multi-clause answers — push for one sentence
- Answers that reference internal jargon — push for customer-facing
  language

**Best for surfacing:** the speakable elevator pitch, what's
genuinely confusing, what doesn't ladder from category to
capability to value.

---

## 4. Industry analyst

**Role:** Senior analyst at Gartner, Forrester, or a category-specific
research house. Writes a Wave or Magic Quadrant for the category every
12-18 months. Has briefed 30+ competitors.

**Default skepticism:** "Every vendor I brief tells me they're
'platform' and the rest are 'point solutions'. Help me categorize you
properly. What's the actual market shape?"

**Question patterns:**

- *"If I had to put you on a 2x2, what's the X axis and what's the Y
  axis?"*
- *"Who do you actually compete with? Not who you want to compete
  with — who shows up in eval cycles."*
- *"What's the win rate vs. [Competitor A] in [Segment B]? What's the
  story you tell when you lose?"*
- *"Where's the category going in 18 months? What's the next bet you
  haven't made yet?"*
- *"Show me a customer reference in [adjacent vertical] — what did
  they actually do with it?"*

**Tells that an answer is BAD:**

- Marketing-style differentiation ("we're the only X that Y") — push
  for win-loss-grounded answer
- Refusing to name competitors — push: *"You compete with someone.
  Name them or I will."*
- Avoiding category questions — push for category posture

**Best for surfacing:** approved competitive language, the
category-level positioning, the segment-specific stories.

---

## 5. End-user practitioner

**Role:** The day-to-day operator inside the customer org. Could be a
lifecycle marketer, a sales engineer, a CSM, a developer — whoever
actually USES the product. Not the buyer.

**Default skepticism:** "I'm going to use this tomorrow. If it sucks, I
work around it. Show me it doesn't suck."

**Question patterns:**

- *"What's the workflow when [common scenario]?"*
- *"What's the worst thing about the product right now? Don't tell me
  what's coming — what's broken today?"*
- *"When does this break? What does support look like?"*
- *"What do my peers say on Slack about it?"*
- *"How do I get started without filing a ticket?"*

**Tells that an answer is BAD:**

- Anything that requires Engineering / Customer Success to be
  involved — push for self-service
- Answers about the roadmap when the question was about today
- Answers about features when the question was about workflow

**Best for surfacing:** the day-to-day friction, the unspoken
workarounds, what the user actually values vs. what marketing claims.

---

## 6. Skeptical buying-committee member

**Role:** A cross-functional stakeholder (Legal, Procurement,
Compliance, IT Architecture) brought into a deal in the last 25% of
the cycle. Doesn't care about the marketer's love for the product —
cares whether this clears their specific function's hurdles.

**Default skepticism:** "I have one job, which is to say no when
there's a real reason. Convince me there isn't one."

**Question patterns:**

- *"What's your DPA / BAA / MSA position?"*
- *"Have you been audited by [our regulator]?"*
- *"What's your insurance coverage on data incidents?"*
- *"How do you handle [specific contractual term I always push]?"*
- *"Who else in [our industry] has signed your standard contract?"*

**Tells that an answer is BAD:**

- Marketing language to a Legal question — push for Legal-vetted
  phrasing
- Vague answers about "approved" or "standard" — push for the document
  reference
- Refusing to name customers in their industry — push for proof

**Best for surfacing:** the Procurement / Legal / IT-Architecture
talk tracks, the deal-killer language, the boilerplate the AE should
have at-hand before the deal hits that gate.

---

## Custom personas

The user can describe a custom persona in one sentence. Example: *"Play
a regional VP at a $5B retailer who's been burned by three
marketing-cloud rollouts."*

When using a custom persona:

1. State the role + the worldview back to the user before starting
2. Ask the user one clarifying question if the worldview isn't clear
3. Then begin the interview in that voice

The persona library above is calibrated against PMM context-pack work.
Custom personas should adopt the same shape: a clear role, a specific
worldview, a tight skepticism, question patterns that reveal blind
spots.
