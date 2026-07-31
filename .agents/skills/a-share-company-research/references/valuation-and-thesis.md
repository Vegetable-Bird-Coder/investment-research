# A-share valuation and thesis framework

## Method selection

Choose based on the economic engine.

| Business type | Often useful | Important cautions |
|---|---|---|
| Stable non-financial cash generator | DCF, FCF yield, EV/EBIT, PE | normalize cycle, capex and working capital |
| Consumer brand | DCF, PE, EV/EBIT | separate volume, price, channel inventory and brand reinvestment |
| Manufacturer | EV/EBITDA, EV/EBIT, DCF | maintenance capex, utilization, working capital, cycle |
| SaaS/software | revenue/gross-profit comps, DCF when mature | retention, services mix, capitalized R&D, stock compensation |
| Bank | P/B with sustainable ROE, dividend model | asset quality, capital, provisioning; generic EV is not useful |
| Insurer | P/EV or relevant book/earnings measures | reserve, solvency, market assumptions and accounting regime |
| Broker | P/B, normalized earnings | market cycle and proprietary risk |
| Commodity/cyclical | NAV, mid-cycle EV/EBITDA or earnings | spot prices and peak earnings can mislead |
| Pre-profit/high uncertainty | scenarios and milestone economics | avoid distant single-case DCF precision |

No method is automatic. Explain why it fits and what it misses.

## Current valuation inputs

Record:

- price, source, exact timestamp and `Asia/Shanghai` timezone;
- whether it is live, delayed, last trade, or last official close;
- trading, suspension, limit and ex-rights/ex-dividend status relevant to comparison;
- share class and diluted share count;
- market capitalization;
- cash, restricted cash, debt and debt-like items;
- minority interests and associates when relevant;
- last reported period and subsequent material events.

Current data must be verified live.

## From value to a price condition

Intrinsic value and a user's acceptable entry condition are different outputs.

Before converting a value range into a price condition, obtain:

- investment horizon;
- minimum required return or discount to value;
- whether dividends are included in the return;
- any explicit scenario the user wants to underwrite.

If these are absent, provide only an unpersonalized value range and sensitivity. Holding status must not alter operating or intrinsic-value assumptions.

## DCF controls

If DCF is appropriate:

- forecast operating drivers, not a single growth rate;
- reconcile EBIT/NOPAT, D&A, capex and working capital to free cash flow;
- distinguish maintenance and growth investment;
- make terminal growth less than the discount rate;
- explain discount-rate construction and currency/inflation consistency;
- bridge enterprise value to equity value;
- show sensitivity to the two or three dominant assumptions.

Do not silently return zero or a number when required inputs are missing.

## Multiples

Check comparability:

- business and segment mix;
- accounting and consolidation;
- growth, margin and return profile;
- balance sheet and capital intensity;
- cycle position;
- governance and liquidity;
- date and market regime.

Historical percentile analysis requires a real historical series. Never estimate a median from the current multiple and its percentile.

## Dividend methods

Confirm:

- dividend per share versus dividend per ten shares;
- ex-date, record date and tax basis;
- ordinary versus special dividend;
- payout sustainability and capital requirements.

DDM is more suitable when distributions and capital constraints drive value; it is not a fallback simply because dividends exist.

## Scenario design

For downside, base and upside specify:

- operating assumptions;
- margins and reinvestment;
- balance-sheet effects;
- valuation method and terminal/multiple assumptions;
- implied range;
- what evidence would move the company into that case.

Do not assign probabilities unless their basis is meaningful. A range can be more honest.

## Falsifiable thesis

Each thesis pillar must contain:

- original expectation;
- evidence ID(s);
- current status;
- disconfirming evidence;
- next observation date;
- invalidation condition.

Distinguish:

- thesis failure;
- valuation becoming less favorable;
- temporary price movement;
- new information that changes the distribution of outcomes.

Price movement alone neither confirms nor refutes a fundamental thesis.

## Decision language

The output may identify:

- evidence that strengthens or weakens a thesis;
- valuation conditions under which expected returns appear more or less attractive;
- questions to resolve before the user makes a decision.

It must not:

- place or schedule trades;
- prescribe automatic position changes;
- infer risk tolerance or suitability;
- present a stop-loss as a substitute for fundamental risk analysis.
