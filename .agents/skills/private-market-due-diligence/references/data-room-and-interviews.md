# Data room and interview protocol

## Data-room index

For every file or dataset record:

| Field | Purpose |
|---|---|
| ID | Stable reference, for example `DR-03.014` |
| Title | Human-readable name |
| Category | Corporate, finance, customer, legal, product, people, etc. |
| Version/date | Distinguish revisions and stale documents |
| Period covered | The business period, not upload date |
| Source/owner | Who produced or selected it |
| Confidentiality | Public, confidential, highly restricted |
| Status | Not reviewed, reviewing, tested, superseded, unresolved |
| Evidence links | Claims in the evidence ledger supported or contradicted |
| Missing counterpart | Source record needed to verify the summary |

Do not rename or overwrite originals. Use hashes when chain of custody matters. Store sensitive originals only in ignored private paths.

## Request design

Ask for the narrowest evidence that can test the claim:

- not “all customer data,” but the fields and periods needed for concentration and cohort analysis;
- not “financials,” but monthly trial balance, bank statements, revenue subledger and reconciliation;
- not “IP documents,” but invention assignment, contractor agreements, registrations and open-source inventory.

For each request state:

- why it matters;
- acceptable format and fields;
- time period;
- whether redaction is acceptable;
- P0/P1/P2 priority;
- what decision it gates.

## Sampling

Sampling must be risk-based and reproducible.

Include:

- largest and smallest items;
- newest and oldest;
- quarter/year-end items;
- churned, refunded, overdue or disputed records;
- related parties and unusual geographies/channels;
- a random component where feasible.

Record population, sampling frame, selection rule, sample size, exceptions and extrapolation limits.

## Management-claim register

| Claim ID | Claim | Speaker/date | Importance | Current support | Independent test | Status |
|---|---|---|---|---|---|---|

Capture the exact definition. “Customer,” “ARR,” “AI-generated,” “active,” “gross margin,” and “pipeline” commonly hide different scopes.

## Management interviews

Use open questions first, then request evidence.

### Founder and strategy

- What must be true for the next 18 months' plan to work?
- Which forecast assumption has the weakest evidence?
- What did the company learn from its largest miss?
- Which competitor or substitute most often wins, and why?
- What information would make a rational investor pass?

### Finance

- Walk from bookings to contracted value, billing, cash and recognized revenue.
- Which adjustments are non-recurring, and what source proves that?
- How accurate were the last four budgets?
- What payments or liabilities are absent from the standard reporting pack?
- Under a no-new-funding case, what is the survival plan?

### Product and customers

- Define active, paid, retained and churned customers.
- Which features drive renewal versus demo appeal?
- What manual work or services are embedded in delivery?
- Which customer cohorts behave worst, and why?
- What would cause the largest customers to switch?

### People and governance

- Where is the company dependent on one person?
- Which senior hires failed or left, and why?
- How are related-party decisions identified and approved?
- What bad news reaches the board late?
- Which investor rights would management resist?

## Independent calls

- obtain required consent and follow applicable law and confidentiality;
- do not misrepresent identity or purpose;
- avoid material non-public information for public securities;
- select contacts independently where possible;
- record sampling bias and commercial relationships;
- separate direct observations from opinion and hearsay.

## Interview output

After each session record:

- date, participants and role;
- direct claims;
- documents promised;
- contradictions with prior evidence;
- follow-ups and owner;
- confidence and possible incentives;
- restricted information that must not be copied into general notes.

