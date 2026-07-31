---
name: investment-research-core
description: Establish a source-backed, auditable standard for investment research. Use for any request to evaluate a company, private-market deal, public security, market, valuation, financial claim, portfolio thesis, or investment memo, especially when current external information or user-provided diligence materials must be reconciled.
---

# Investment Research Core

Use this skill as the evidence and decision-governance layer beneath every investment workflow. The objective is not to sound certain; it is to make the chain from source to conclusion inspectable.

## Start Here

1. Define the decision being supported: learn, screen, enter diligence, negotiate, approve, monitor, or revisit.
2. State the subject, jurisdiction, security/deal type, research cutoff date, and available time.
3. Resolve ambiguous company identities before collecting data.
4. Ask only for missing information that would materially change the route. Otherwise proceed with explicit assumptions.
5. Read:
   - `references/source-policy.md`
   - `references/evidence-standard.md`
   - `references/output-contract.md`

For private companies, activate `$private-market-due-diligence`. For A shares, activate `$a-share-company-research`.

## Build the Evidence Base

### 1. Write testable claims

Convert the research question into claims that could be supported, contradicted, or left open. Avoid vague claims such as “the market is huge.” Prefer “the addressable market for the defined customer and geography was X in period Y under definition Z.”

### 2. Collect in source order

Start with original regulatory, legal, transaction, financial, contract, and operating records. Use secondary reports to triangulate or challenge, and discovery-only sources to find originals.

Current facts require live verification. Preserve the original URL or data-room reference, dates, version, and a locator such as page, table, section, filing number, or API parameters.

### 3. Classify every decision-relevant statement

Use exactly one:

- `fact`: directly supported by a cited source.
- `inference`: reasoning derived from named evidence IDs.
- `assumption`: an unverified input used for a scenario or model.
- `unknown`: an important open question.

Do not relabel management claims as independently verified facts. Record both their origin and their verification status.

### 4. Maintain a ledger

Use `../../../templates/evidence-ledger.jsonl.example` as the portable format. Keep one JSON object per line and stable IDs such as `E-001`.

When a ledger is created or changed, run:

```bash
python3 .agents/skills/investment-research-core/scripts/validate_evidence.py \
  path/to/evidence-ledger.jsonl --strict
```

### 5. Reconcile conflicts

When sources disagree:

1. confirm entity, definition, period, unit, consolidation scope, and revision status;
2. prefer the source authoritative for that specific claim;
3. retain both records;
4. explain the likely reason for the difference;
5. mark the conclusion unresolved if the conflict remains material.

Never silently average conflicting facts.

## Analyze Without Collapsing Uncertainty

### Calculations

- Show input values, formulas, units, periods, and transformations.
- Distinguish reported, adjusted, modeled, and derived values.
- Treat missing values as unknown, never zero or “pass.”
- Reconcile totals and cross-foot financial tables.
- For forecasts, separate management guidance, consensus, and analyst assumptions.

### Confidence

Assess confidence claim by claim, based on source reliability, independence, recency, completeness, and agreement. Do not convert confidence into false numerical precision.

### Red team

Before writing the conclusion:

- state the strongest counter-thesis;
- search for disconfirming evidence;
- identify incentives and possible source bias;
- name the assumption with the largest decision impact;
- specify evidence that would reverse the current view;
- distinguish lack of evidence from evidence of absence.

## Deliver a Decision-Ready Result

Follow `references/output-contract.md`. Lead with the current view and its conditions, then show facts, reasoning, assumptions, unknowns, downside, and next verification steps.

Use ranges and scenarios for valuation. A recommendation, when explicitly requested, must be one of:

- continue research;
- proceed conditionally;
- pause;
- pass;

and must include gates, kill criteria, and confidence. Do not execute trades or external actions.

## Quality Gates

Do not present the work as decision-ready until:

- identity and cutoff date are explicit;
- material facts have reproducible citations or data-room locators;
- fact, inference, assumption, and unknown are separated;
- units and financial periods are normalized;
- conflicting evidence is visible;
- at least one credible counter-thesis is addressed;
- key calculations can be reproduced;
- missing evidence and next actions are prioritized;
- no confidential material or credential is exposed.
