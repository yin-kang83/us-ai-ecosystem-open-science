# Financial Distress, Value Transfer, and the Twin Structure of the U.S. AI Ecosystem

**Paper DOI: [10.5281/zenodo.24912613](https://doi.org/10.5281/zenodo.24912613)** · Reproducibility repository (public subset).

- GitHub: https://github.com/yin-kang83/us-ai-ecosystem-open-science
- Gitee mirror: https://gitee.com/yin-kang83/us-ai-ecosystem-open-science

> This repository is the clean public reproducibility subset. The full private research workspace (internal reports, drafts, licensed market data) is kept in a private repository and is not part of this public record.

Open-science release (2026-12-07) of the working paper and replication materials.

## Contents
- `paper/working-paper-US-AI-distress-v1.3-open.md` — working paper (English).
- `replication/` — sanitized Python scripts (data builders, independent 8-K event validation, AUC/PR metrics, twin structure, contract cash-flow, Oracle stress scenarios).
- `data/` — public-data-derived tables (SEC XBRL, SEC 8-K events, SEC 424B4 facts, FRED credit series, model outputs).
- `charts/` — key figures.
- `SELF-AUDIT.md` — pre-release self-audit (secrets, licenses, data rights, claims).

## Data sources
SEC EDGAR/XBRL and SEC filings (public domain); FRED (public, attribution); public disclosures and press reports where noted (L2). Third-party market-price data are **not** redistributed. See `data/DATA-SOURCES.md`.

## Reproduction
Scripts expect `data/` in the package root and write to an output folder; set `ROOT`, `OUT`, `DATA` at the top of each script. `independent_labels.py` queries SEC EDGAR full-text search; `e16_discriminant.py` reproduces the AUC/PR metrics. Python 3.11+, pandas, numpy, scipy, statsmodels, scikit-learn, matplotlib.

## Licenses
Text and data: CC BY 4.0. Code: MIT. See LICENSE files.

## Disclaimer
Not investment advice, not a credit rating. Independent research; no funding, no positions, no conflicts of interest.


## Citation
```bibtex
@misc{yin2026ai_ecosystem,
  title   = {Financial Distress, Value Transfer, and the Twin Structure of the U.S. AI Ecosystem},
  author  = {Yin, Kang},
  year    = {2026},
  version = {1.3},
  doi     = {10.5281/zenodo.24912613},
  url     = {https://doi.org/10.5281/zenodo.24912613}
}
```


## Chinese public edition (v2.6)
- DOI: [10.5281/zenodo.24912624](https://doi.org/10.5281/zenodo.24912624)
- Files: `public-edition/US-AI-ecosystem-public-edition-v2.6-zh.md` / `.docx`
- This is the Chinese public edition (v2.6) approved through the independent review gate; the English working paper is the version above.

## Corrections and responses (30 days)

**Open window:** 2026-12-07 to 2027-01-06 — see the pinned call-for-corrections issue in this repository (GitHub Issues; Gitee Issues mirror).
We welcome factual corrections. Please open an issue in this repository (GitHub Issues; Gitee Issues mirror) with the specific claim and public source. We will verify and, where warranted, correct within **30 days** and record the change in the repository history.
