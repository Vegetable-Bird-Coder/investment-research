---
name: a-share-company-research
description: Research an A-share listed company from primary Chinese disclosures, normalize financial periods, analyze business quality and industry-specific valuation, and maintain a falsifiable thesis. Use for A-share company overviews, earnings reviews, valuation questions, watchlist or position updates, announcement impact, peer comparison, and evidence-based screening.
---

# A-Share Company Research

Use this skill for fundamental research on companies listed on the Shanghai, Shenzhen, or Beijing stock exchanges. It is designed for low-frequency personal investing, not automated trading.

Always use `$investment-research-core` for evidence governance. Never invoke the legacy global `china-stock-analysis`.

## 1. Verify Identity and Scope

Confirm:

- company legal name and common name;
- six-digit code and exchange;
- share class and relevant listing;
- research question and cutoff date;
- whether this is screening, learning, or a position review when that context would materially change the requested decision output;
- whether current price and valuation are required.

If a code or company name is ambiguous, resolve it from the exchange or issuer before analysis.
Holding status may change risk framing or the next decision, but never the operating forecasts or intrinsic-value assumptions.

## 2. Build a Primary-Source Timeline

Read `references/source-and-normalization.md`.

Collect the smallest set needed:

- latest annual, interim and quarterly reports;
- prior comparable periods;
- earnings forecasts or preliminary results;
- audit opinion and internal-control report;
- exchange inquiry letters and company replies;
- regulatory penalties and litigation;
- financing, M&A, asset sales and related-party transactions;
- shareholder changes, pledges, repurchases and management changes;
- material customer, product, capacity or policy announcements where relevant.

Current events, price, management, rules and ownership must be verified live and labeled with date/time.

Do not use finance portals or AKShare as the only source for a material claim. Convenience data may accelerate collection, but reconcile it to the filing.

## 3. Normalize Before Comparing

Identify every figure as:

- annual, half-year, nine-month cumulative or single-quarter;
- reported, restated, preliminary, forecast or analyst-derived;
- consolidated or parent-company;
- CNY/yuan, thousand, ten-thousand, million or hundred-million;
- continuing operation, disposal, acquisition or changed consolidation scope.

Derive single quarters and TTM only with consistent periods and restated comparatives. Retain formulas and source cells.

Missing values remain unknown. Do not let a screen pass because ROE, leverage, dividend yield, audit status or another filter is absent.

## 4. Understand the Business Drivers

Explain:

- products/services and customer decision;
- revenue and profit pools by segment, geography and channel;
- volume, price, mix, capacity/utilization and cost drivers;
- competitive advantage and evidence of durability;
- cyclicality, regulation, technology substitution and capital intensity;
- management capital allocation and related-party behavior.

Separate company execution from industry cycle, accounting effects, one-offs, subsidies, disposals, impairment and currency.

## 5. Test Financial Quality

At minimum analyze:

- revenue, gross profit, operating profit and attributable profit bridges;
- operating cash flow, capex and a clearly defined free-cash-flow measure;
- receivables, contract assets/liabilities, inventory and working capital;
- cash, restricted funds, interest-bearing debt and debt-like obligations;
- returns on capital with numerator/denominator definitions;
- dilution, share-based compensation, dividends and buybacks;
- audit qualification, restatement and internal-control issues.

Use sector-appropriate metrics. Banks, insurers, brokers, property developers, commodity producers, manufacturers, consumer brands and software firms require different financial and valuation logic.

## 6. Form a Falsifiable Thesis

Write:

- one core thesis;
- three to five supporting pillars;
- the strongest bear case;
- evidence for and against each pillar;
- catalysts or verification windows;
- explicit invalidation conditions;
- important unknowns.

Use `$thesis-tracker` and `../../../templates/public-equity-thesis.md`, but convert any “increase / trim / exit / stop-loss” field into a user-reviewed decision signal. Do not execute or automate a trade.

## 7. Value by Business Model

Read `references/valuation-and-thesis.md`.

If current valuation is requested:

- verify current price, source, Asia/Shanghai timestamp, live/last-close status, trading status, and relevant ex-rights/ex-dividend adjustment;
- state share-count, treasury-share, dilution, cash and debt treatment;
- choose methods appropriate to the sector and earnings/cash-flow stability;
- compare history only after checking regime and accounting consistency;
- produce downside/base/upside ranges and sensitivities.

Before translating an intrinsic-value range into a personal price condition, obtain the user's horizon and minimum required return or explicitly leave the output as an unpersonalized value range. Never infer those preferences from whether the user already holds the shares.

Do not:

- infer historical median valuation from current percentile;
- average DCF, DDM and multiples without a reason;
- use one PE/ROE/debt threshold for all sectors;
- turn a one-day decline into a positive quality score;
- output a single “correct buy price” unsupported by scenarios.

## 8. Deliver

Default output:

1. identity, scope and cutoff;
2. provisional view and confidence;
3. primary-source fact timeline;
4. business and financial drivers;
5. financial-quality checks;
6. valuation scenarios, if requested;
7. thesis, counter-thesis and invalidation;
8. risks, unknowns and next verification;
9. direct source links and definitions.

When evidence is insufficient, produce a research plan rather than a forced rating.

## Stop Conditions

Pause or qualify the result when:

- official filings cannot be located or identity remains ambiguous;
- comparable periods cannot be reconciled;
- current valuation lacks a reliable price/share-count timestamp;
- a material accounting, legal or sector issue requires a qualified specialist;
- the user requests trading execution or access to a brokerage account.
