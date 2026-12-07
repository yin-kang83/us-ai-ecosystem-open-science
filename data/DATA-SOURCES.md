# Data sources and licenses

| File(s) | Source | License/notes |
|---|---|---|
| us_multiyear_statements.csv, multiyear snapshots/medians | SEC XBRL companyfacts (10-K) | Public domain |
| independent_distress_events.csv | SEC 8-K Item 1.03/2.04/3.01 via EDGAR full-text search | Public domain |
| anthropic_424b4_facts.json | Anthropic 424B4 (SEC, 2026-11-19) | Public filing |
| oracle_offbalance.json, oracle_stress_scenarios.csv | Oracle FY2026 10-K (SEC) + model outputs | Filing public; model outputs author's |
| us_twin_*.csv | author's estimates from public disclosures + market data | author's calculations |
| us_model_company_survival.csv | public disclosures/press (L2) | media sources noted in paper |
| credit_BAMLH0A0HYM2.csv etc. | FRED (Federal Reserve Bank of St. Louis) | public, attribution recommended |
| us_hhi_timeseries.csv, us_valuation_percentiles_timeseries.csv | author's calculations from SEC XBRL / public data | author's calculations |
| us_event_contagion*.csv | author's event study; underlying prices not redistributed | calculations only |

Third-party market prices (Sina/AKShare/Tushare) are not redistributed; users must obtain their own licensed data to re-run price-based steps.
