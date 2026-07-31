# A-share sources and financial normalization

## Source hierarchy

### Primary disclosure

Use, in order appropriate to the listing:

- Shanghai Stock Exchange: `sse.com.cn`
- Shenzhen Stock Exchange: `szse.cn`
- Beijing Stock Exchange: `bse.cn`
- CNInfo / 巨潮资讯: `cninfo.com.cn`
- issuer investor-relations or announcement archive
- China Securities Regulatory Commission: `csrc.gov.cn`

For legal identity, ownership and administrative records, use the competent registry or regulator. For industry and macro facts, prefer the National Bureau of Statistics, ministries, customs, central bank and other official bodies.

An issuer copy can improve access, but the exchange/CNInfo filing is preferred when version or timestamp matters.

### Secondary and convenience sources

Broker research, industry associations, reputable news, expert interviews, data vendors and libraries such as AKShare can help discover or compare information.

They must not replace the original filing for:

- reported financials;
- audit opinion;
- shareholder and pledge data;
- penalties, inquiry letters or material transactions;
- current corporate actions;
- the exact wording of guidance or forecasts.

Record vendor field definitions and adjustment conventions before using historical price or valuation series.

## Filing set

For a normal review collect:

- latest annual report and audit opinion;
- latest interim or quarterly report;
- prior-year same period and prior annual report;
- restatement/correction announcements;
- earnings forecast or preliminary result, if any;
- inquiry letters and responses;
- material event announcements relevant to the thesis.

Search both current and former names when necessary.

## Period normalization

Chinese quarterly income statements and cash-flow statements commonly report cumulative year-to-date figures.

If scope and accounting are consistent:

- Q1 single quarter = Q1 cumulative
- Q2 single quarter = H1 cumulative − Q1 cumulative
- Q3 single quarter = 9M cumulative − H1 cumulative
- Q4 single quarter = FY cumulative − 9M cumulative

For TTM at period `t`:

```text
TTM = latest YTD + prior full year − prior-year comparable YTD
```

Do not apply these formulas when:

- comparative periods were restated differently;
- consolidation scope materially changed;
- a business was classified as discontinued;
- units/currency differ;
- the line item changed definition;
- the “quarter” source already reports a single period.

Label derived values and keep the component citations.

## Balance-sheet and share-count dates

Balance-sheet items are point-in-time. Do not add quarters. Match enterprise/equity valuation to the nearest relevant balance-sheet date and adjust known subsequent events.

For per-share calculations record:

- issued shares;
- treasury shares or repurchased but not cancelled shares;
- restricted/option/convertible dilution;
- weighted-average shares for EPS versus period-end diluted shares for valuation;
- bonus issues, splits and rights issues.

## Reported versus adjusted

Keep separate:

- attributable net profit;
- non-recurring gains/losses;
- “扣非” profit;
- operating cash flow;
- analyst adjustments.

“扣非” is a disclosed regulatory measure, not automatically economic recurring profit. Review subsidies, disposals, impairments, fair-value changes, restructuring, related-party items and capitalized expenses individually.

## Cash and debt

Do not treat all reported cash as freely distributable. Check:

- restricted funds;
- pledged deposits;
- customer or project funds;
- minority-owned subsidiary cash;
- offshore/onshore transfer constraints;
- bills, factoring, leases, guarantees and other debt-like items.

Define net debt explicitly.

## Data-quality checks

- cross-foot statements and note tables;
- reconcile revenue/receivables/cash-flow movements;
- compare report PDF/XBRL/vendor extracts;
- check audit opinion and key audit matters;
- identify corrections and latest versions;
- preserve original unit and then show normalized unit;
- fail visibly when a field is absent or an API schema changed.

## Sector exceptions

### Banks

Liabilities are operating inputs. Focus on asset quality, NIM, fee income, deposit franchise, NPL formation, provisioning, capital and ROE; generic industrial net-debt rules are inappropriate.

### Insurers

Separate underwriting, investment results, reserve assumptions, solvency, embedded value/new-business value where applicable, and accounting-regime changes.

### Brokers

Separate brokerage, investment banking, asset management, interest and proprietary trading; consider capital and market-cycle sensitivity.

### Property developers

Analyze contracted sales, collections, project/land inventory, completion obligations, restricted cash, joint ventures and debt maturity, not just reported gross margin.

### Commodity and cyclicals

Bridge volume, realized price, grade/mix, cash cost, capex, reserves/capacity and cycle assumptions. Mid-cycle earnings may be more useful than spot PE.

