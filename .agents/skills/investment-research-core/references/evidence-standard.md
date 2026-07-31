# Evidence standard

## Minimum evidence record

Each record should contain:

| Field | Meaning |
|---|---|
| `id` | Stable unique ID, for example `E-001` |
| `claim` | One testable statement |
| `classification` | `fact`, `inference`, `assumption`, or `unknown` |
| `status` | `supported`, `partially_supported`, `contradicted`, `unverified`, or `open` |
| `confidence` | `high`, `medium`, or `low` |
| `as_of` | Date the claim describes or was assessed |
| `source` | Source metadata for sourced facts |
| `basis_ids` | Evidence IDs used by an inference |
| `notes` | Definitions, limitations, conflicts, or next test |

For a sourced fact, `source` should include:

- `title`
- `publisher`
- `source_tier`: `S1`, `S2`, `S3`, or `S4`
- `independence`: `company`, `counterparty`, `independent`, or `unknown`
- `url` or `source_ref`
- `accessed_at`
- `locator` where practical
- `published_at` when known

## Classification tests

### Fact

Ask: “Could a reviewer open the cited material and see direct support for this exact statement?”

If not, it is probably an inference, assumption, or unknown.

Management saying “we have 120 customers” is a fact about what management stated. It is not yet an independently verified fact that 120 qualifying customers exist.

### Inference

An inference must:

- cite one or more `basis_ids`;
- provide a `reasoning` field that explains the reasoning step;
- provide `alternative_explanations` as a non-empty list;
- carry confidence no higher than its weakest material evidence permits.

### Assumption

An assumption must:

- identify its `scenario` as `downside`, `base`, `upside`, `sensitivity`, or `shared`;
- identify where it enters the model in `model_use`;
- have a base, downside, and/or upside range when material;
- not be written in past tense as though observed;
- include a concrete `validation_route`.

### Unknown

An unknown should state:

- why the question matters in `notes`;
- what `resolution_evidence` would resolve it;
- its `priority`: `P0`, `P1`, or `P2`;
- `safe_to_proceed`: whether work can continue safely without it.

## Confidence rubric

`high`:

- direct, authoritative and appropriately scoped evidence;
- key definitions and dates are clear;
- independent or system-level cross-checks agree;
- no unresolved material conflict.

`medium`:

- credible evidence exists but is first-party, incomplete, lagged, sampled, or weakly triangulated;
- the conclusion is likely but not fully verified.

`low`:

- indirect, discovery-only, stale, ambiguous, single-source, or materially conflicted;
- the statement is primarily an estimate or assumption.

Confidence is not probability and must not be averaged into a universal score.

## Freshness

Use the date relevant to the claim:

- point-in-time: cap table, cash, debt, headcount, price;
- period: revenue, churn, cohort, market volume;
- event date: financing, litigation, penalty, product launch;
- access date: mutable webpage or API.

Current-state claims must be rechecked when there is a meaningful chance they changed.

## Quoting and copyright

Use short excerpts only when exact language matters. Prefer a locator and a faithful paraphrase. Do not reproduce entire proprietary reports, contracts, articles, or data-room documents.

## Evidence completeness

Before a decision memo, ask:

- Which conclusion depends on only one source?
- Which management claim lacks system or counterparty support?
- Which source was selected by the target?
- Which period, customer, subsidiary, or geography is missing?
- Which negative evidence might be absent because it was not requested?
- What would a skeptical investor test next?
