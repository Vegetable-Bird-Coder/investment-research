---
name: private-market-due-diligence
description: Structure and execute evidence-led due diligence for venture capital, growth equity, private equity, secondary, or other private-company investments. Use when screening a private company, planning a data room, testing management claims, analyzing a financing round, assessing unit economics and valuation, defining kill criteria, or preparing an investment committee memo.
---

# Private Market Due Diligence

Use this skill for private-company decisions from first look through investment committee and later monitoring. Adapt the depth to stage, deal type, capital at risk, time, and information access.

Always use `$investment-research-core` for source and evidence governance.

## Choose the Diligence Level

### Level 1 — Rapid screen

Use when deciding whether to spend more time.

Deliver:

- verified identity and round context;
- business model and customer problem;
- financing need, no-new-funding runway, expected closing gap, and post-close pro forma runway;
- three reasons to continue;
- three reasons to stop;
- top five evidence gaps;
- preliminary valuation framing, if enough information exists.

Do not simulate a full diligence conclusion from a pitch deck.

### Level 2 — Preliminary diligence

Use before partner review, term-sheet interest, or a material allocation of time.

Add:

- management-claim register;
- market and customer triangulation;
- normalized historical financials;
- unit economics or operating drivers;
- cap table, dilution and governance review;
- legal/regulatory scan;
- scenario model and prioritized kill criteria.

### Level 3 — Full diligence

Use for an investment decision or binding transaction stage.

Add:

- source-system and sample testing;
- independent customer/supplier/expert calls;
- quality of earnings and cash reconciliation;
- detailed legal, tax, IP, technology, cyber and compliance workstreams;
- reference checks and management assessment;
- terms, downside protection, portfolio fit and post-investment plan;
- investment committee memo with unresolved conditions.

## Core Workflow

### 1. Frame the decision

Record:

- legal entity, jurisdiction, product, stage and sector;
- new issue, secondary, SAFE/note, preferred equity, common equity, control or minority;
- proposed check, round size, pre/post-money valuation and key rights;
- decision deadline and next gate;
- user constraints, portfolio context and known conflicts.

Use `../../../templates/private-market-intake.md`.

### 2. Build the claim map

List the claims that must be true for the investment to work:

- customer problem and willingness to pay;
- market boundary and growth;
- product differentiation and durability;
- acquisition, retention and gross-margin behavior;
- management capability and integrity;
- financing runway and milestones;
- regulatory or execution feasibility;
- plausible exit and return path.

For each claim, specify the confirming evidence, disconfirming evidence, owner, and deadline.

### 3. Index the data room

Read `references/data-room-and-interviews.md`. Create a document index with version, period, source, confidentiality, review status, and missing counterpart.

Use `$dd-checklist` to manage requests and status, but tailor it to venture, growth, minority or control context. Receipt of a file is not completion; record what was actually tested.

### 4. Execute workstreams

Read `references/workstreams.md`. Prioritize by expected decision impact rather than processing every folder in order.

Start with P0 questions likely to invalidate:

- legal identity or ownership inconsistency;
- fabricated or low-quality revenue;
- insufficient cash or hidden liabilities;
- customer concentration or churn;
- non-owned IP or regulatory impossibility;
- founder integrity, related-party or governance concerns;
- valuation and terms that make a reasonable return implausible.

### 5. Test economics

Normalize revenue, gross profit, operating expense, cash, debt, working capital and capex. Reconcile management summaries to source records.

For recurring, subscription, marketplace or usage businesses, use `$unit-economics`, but:

- define numerator, denominator, cohort, period and gross-margin basis;
- calculate from customer-level data when available;
- segment by customer type and channel;
- treat published benchmark thresholds as context, not pass/fail rules;
- expose data exclusions and survivorship bias.

### 6. Triangulate management claims

For each material claim, seek at least one different evidence type:

- source-system or legal record;
- transaction-level sample;
- independent customer, supplier, employee or expert evidence;
- external official statistic or registry.

Management explanations may resolve a discrepancy, but do not independently verify it.

### 7. Model valuation and return

Read `references/valuation-and-decision.md`. Select methods by company stage and business model. Show dilution, financing needs, ownership, liquidation preferences, exit assumptions, MOIC/IRR where relevant, and downside cases.

Never force a DCF onto a pre-revenue company or use a single revenue multiple without explaining comparability and capital requirements.

### 8. Red-team the deal

Write the strongest pass case. Then define:

- kill criteria;
- conditions precedent;
- terms that could mitigate but not erase risk;
- facts that would reverse the view;
- monitoring triggers after investment.

Separate risks that are unpriced, uninsurable, uncontractable, and merely operational.

### 9. Prepare the decision material

Use `../../../templates/investment-memo.md` and `$ic-memo` after the evidence ledger is substantially complete.

The memo must show:

- confirmed facts;
- inferences and assumptions;
- unresolved P0/P1 items;
- base/upside/downside cases;
- counter-thesis;
- recommendation and human decision gates.

## Stop Conditions

Pause and tell the user when:

- the company identity or transaction is ambiguous;
- requested analysis would require disclosing protected data;
- legal, tax, regulatory or technical specialist review is necessary;
- financial tables do not reconcile and the difference is material;
- a P0 data gap prevents a defensible conclusion;
- a requested external action exceeds read-only research authority.
