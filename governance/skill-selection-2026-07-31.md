# Investment Skill selection review — 2026-07-31

## Objective

Build a portable, read-only-first research stack for:

1. near-term private-market screening and due diligence;
2. later A-share fundamental research;
3. reproducible external-information retrieval;
4. evidence and decision governance across both.

Popularity and installation count were treated as discovery signals, not quality evidence.

## Evaluation criteria

| Criterion | What was checked |
|---|---|
| Decision relevance | Does it improve sourcing, diligence, financial analysis, valuation or thesis monitoring? |
| Source quality | Does it prefer original filings/data and preserve provenance, dates, parameters and limits? |
| Correctness | Are formulas, metric definitions, missing values and industry differences handled defensibly? |
| Maintenance | Recent activity, upstream status, versioning, tests and API drift controls |
| Permission surface | Network domains, credentials, browser cookies, account access, writes and trading capability |
| Portability | Open format, license, project-local installation and reproducible version pin |
| Failure behavior | Does it fail visibly, or silently invent/pass/return zero when data is missing? |

## Selected

### Project custom skills

The project-specific layer is authoritative because no reviewed upstream package combined:

- evidence provenance;
- private-market workflows across venture, growth and buyout;
- China official-disclosure priorities;
- safe decision boundaries.

Selected:

- `investment-research-core`
- `private-market-due-diligence`
- `a-share-company-research`

### Anthropic Financial Services

Source: <https://github.com/anthropics/financial-services>

Selected as bounded methodology components:

- `dd-checklist`
- `ic-memo`
- `unit-economics`
- `thesis-tracker`

Strengths:

- focused, readable workflows;
- maintained by a primary vendor;
- useful diligence and memo structure;
- Apache-2.0 licensing.

Limitations:

- private-equity language sometimes assumes buyout/control transactions;
- SaaS benchmark thresholds are generic;
- thesis tracker contains action-oriented fields.

Project treatment:

- fixed to commit `eb0c1ea962d4c6cee07f4920e36b1aa7a025d320`;
- custom private-market workflow determines stage and scope;
- benchmarks are context only;
- all position-change fields require user review and cannot trigger execution.

### K-Dense database-lookup

Source: <https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/database-lookup>

Strengths:

- explicit endpoints, parameters, pagination and count reconciliation;
- official macro, regulatory, patent and statistical databases;
- bounded-call and untrusted-response rules;
- versioned metadata and MIT licensing.

Limitations:

- the package is broad: most of its 78 database references are irrelevant to ordinary investment work;
- some databases need named API keys;
- upstream allows narrow `.env` inspection and shell requests;
- SEC support is lower-level than a dedicated EDGAR library.

Project treatment:

- fixed to commit `ab2f84ab10597c59fac186ecda6d5edd5dcc8b92`;
- route only to the database relevant to the current question;
- default-deny credential inspection;
- use official statistics/regulatory data, not Alpha Vantage as a substitute for filings.

## Deferred, not rejected

### EdgarTools Core

Source: <https://github.com/dgunning/edgartools>

Strong candidate for a future US public-company workflow because it reads SEC EDGAR/XBRL directly and has a mature tested codebase. It is not installed now because current priorities are private markets and A shares. It also requires an SEC-compliant identity header and a project wrapper that preserves accession, form and period.

### Agent Reach

Useful as a broad discovery/collection layer, but not investment-specific. It may expand platform, browser, cookie or account permissions without improving financial-source governance. Keep isolated until a concrete source cannot be reached through read-only web/API methods.

### a-stock-data

Source: <https://github.com/simonlin1212/a-stock-data>

Potential source-adapter ideas for CNInfo, exchanges and market data. Not installed because the upstream skill is very large, lacks strong test/CI coverage, writes outside the project, and mixes collection with unsupported universal valuation and trading heuristics. A future adapter should be a clean-room, read-only, official-source-first subset.

### Longbridge market data

Source: <https://github.com/longbridge/skills>

Could be useful for real-time A/H/US quotes and cross-listing analysis. Deferred because of vendor bias and proximity to account/subscription/trading capabilities. Only reconsider for an explicit timestamped market-data need.

### Portfolio optimization and pre-ST filters

The reviewed GitHub candidates were either weakly tested or narrowly tied to rule sets that can change. They may be revisited as separate, testable modules; neither belongs in the first research foundation.

## Rejected

### Legacy china-stock-analysis

The prior global copy matched a skill later removed by its upstream repository. A reproducible audit found:

- broken current AKShare financial statement and valuation calls;
- incorrect handling of wide financial tables;
- filters that silently ignore missing ROE, leverage and dividend fields;
- unbounded shareholder requests;
- DCF paths that can silently emit zero value;
- dividend-unit and ordering errors;
- cumulative-period double counting;
- unsupported cross-industry scoring and recommendation logic;
- no tests, lockfile, schema checks or numerical regression coverage.

It was moved to `~/.agents/skills-disabled/china-stock-analysis` rather than deleted.

### Trading-oriented bundles

Bundles with MiniQMT, IBKR, broker login or order execution were excluded. Trading permission is outside this project’s read-only research scope and increases both operational and credential risk.

### Thin API wrappers

Skills that only wrap Yahoo Finance, AKShare, proprietary quote APIs or search without source lineage, schema tests and visible failure handling were not installed.

### Vibe-Research / global-stock-data

The reviewed Vibe-Research project is a full FastAPI/React/MCP application rather than a bounded Skill. Its A-share adapter contained field-mapping and silently ignored parameter risks, while valuation examples hard-coded forward EPS and a universal target PE. The related `global-stock-data` Skill is exceptionally large, lacks focused tests/CI, contains stale SEC identity/rate-limit patterns, and over-interprets options volume/open-interest proxies. These are unsuitable as decision primitives.

## Update procedure

Do not update vendored skills directly to a floating branch.

1. Read `governance/skill-registry.yaml`.
2. Resolve the new upstream commit.
3. Diff only the installed skill paths.
4. Review new commands, domains, credential access, writes and decision language.
5. Re-run Codex `quick_validate.py` on every skill.
6. Run `python3 scripts/validate_framework.py` and the project tests.
7. Forward-test evidence, private-market and A-share scenarios.
8. Update the pinned commit and this review record only after the audit passes.
