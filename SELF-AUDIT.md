# Pre-release self-audit (2026-12-07)

## 1. Secrets/PII
- [x] Scanned package: no API keys, tokens, credentials, e-mail accounts, phone numbers.
- [x] Scripts sanitized: absolute local paths replaced with ROOT/OUT/DATA; no credentials.
- [x] Excluded: internal bus logs, task files, reviewer correspondence, private keys, ORCID account files.

## 2. Data rights
- [x] Third-party market prices (Sina/AKShare/Tushare) NOT included; only derived/aggregated tables.
- [x] SEC filings/XBRL: public domain; FRED: public with attribution.
- [x] Model outputs/estimates marked as author's calculations.
- [x] No confidential/personal data.

## 3. Claims/language (defamation risk)
- [x] Replaced "broken-but-alive" with neutral factual wording.
- [x] Oracle stress results explicitly labeled scenario projections, not default/credit predictions.
- [x] Company-specific claims traceable to L1 filings or L2 press sources; judgments labeled.
- [x] Not investment advice / not credit rating / no positions / no funding (disclaimer retained).

## 4. Code quality/reproducibility
- [x] Scripts included for core results; third-party-data-dependent steps documented as requiring user-supplied data.
- [x] README documents environment and steps; data sources documented.
- [x] Known limitation: price-based twin/event analyses need user-supplied adjusted prices.

## 5. Residual risks / open items
- Working paper is a preprint, not peer-reviewed.
- Some model-layer figures rely on L2 press reports (labeled).
- Zone/region-agnostic; no legal advice.
