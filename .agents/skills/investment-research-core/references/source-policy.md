# Source policy

## Source classes

Use the strongest source that is authoritative for the exact claim. “Primary” describes proximity to the claim, not truthfulness or independence.

### S1 — Authoritative records

Examples:

- regulatory filings, exchange announcements, court and registry records;
- signed transaction documents, cap tables, board resolutions and legal opinions;
- audited financial statements and bank confirmations;
- official statistical databases with documented methodology.

Strength: high authority for what the record says.  
Limit: a filing can still contain estimates, management representations, later corrections, or narrow legal definitions.

### S2 — First-party operating evidence

Examples:

- contracts, invoices, purchase orders, bank receipts and product telemetry;
- customer-level exports, cohort tables and source-system reports;
- management interviews, internal budgets and board materials.

Strength: close to the operation and often granular.  
Limit: selection, definition, access, manipulation, and management-bias risk. Reconcile samples across systems.

### S3 — Independent secondary evidence

Examples:

- direct customer, supplier, former employee, channel or expert interviews;
- government or industry studies not authoritative for the specific company;
- reputable research, court reporting and media with disclosed methods.

Strength: independent triangulation.  
Limit: sampling, recall, methodology, paywall, lag, and reporter interpretation.

### S4 — Discovery-only material

Examples:

- aggregators, data vendors without lineage, search snippets;
- social media, forums, promotional content and anonymous claims;
- LLM summaries without direct source support.

Strength: fast lead generation.  
Limit: do not use as sole support for a material conclusion. Find the original or mark the claim unverified.

## Independence is a separate dimension

Record whether the source is:

- `company`: produced or selected by the target or issuer;
- `counterparty`: produced by a customer, supplier, investor, lender, auditor or regulator with its own incentives;
- `independent`: not economically controlled by the target for this claim;
- `unknown`.

A management presentation may be S2 but company-originated. A regulator filing may be S1 yet reproduce management data. Describe both dimensions.

## Preferred order by topic

| Topic | Preferred evidence | Cross-check |
|---|---|---|
| Legal identity and ownership | registry, charter, cap table, shareholder records | financing documents, board minutes |
| Revenue | audited ledger, contracts, invoices, bank receipts | tax filings, customer confirmation |
| Customers and retention | customer-level source export | contracts, invoices, independent calls |
| Product use | raw telemetry with metric definition | customer calls, billing, support logs |
| Market size | bottom-up customer/count/price evidence | official statistics, independent studies |
| Regulation | law, rule, regulator decision | qualified counsel; commentary only for interpretation |
| A-share disclosure | exchange/issuer filing | regulator, audited statements, official statistics |
| Current price or capital markets event | exchange/official announcement with timestamp | reputable market-data provider |

## Search and browsing

- Search results and snippets are discovery tools.
- Open the source and verify the exact claim before citing it.
- Prefer stable deep links to filings or documents.
- Record access date for mutable pages and APIs.
- If a source is inaccessible, say what was visible and do not imply the full document was reviewed.

## Conflicts and corrections

Check, in order:

1. entity and subsidiary scope;
2. definition and calculation method;
3. reporting period and cutoff;
4. currency, units and tax treatment;
5. consolidated versus standalone;
6. audited, unaudited, forecast or estimate;
7. original versus revised/restated filing.

Never delete a superseded evidence record. Mark its status and link the replacement.

