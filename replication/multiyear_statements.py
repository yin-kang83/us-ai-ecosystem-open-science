"""SEC XBRL multi-year statements builder.\n\nSanitized for the open-science release: absolute paths were replaced by\nROOT/OUT/DATA variables; set these at the top of the script.\n"""\n# -*- coding: utf-8 -*-
"""多期财务报表分析：从 SEC XBRL companyfacts 抽取 55 家 AI 链公司 2018–2026 三大报表科目并计算指标。"""
import json
import numpy as np
import pandas as pd
from pathlib import Path

REPO = Path(r"ROOT")
D = Path(r"OUT")
FACTS = Path(r"DATA\sec_facts"); FACTS.mkdir(parents=True, exist_ok=True)
SUB = Path(r"DATA\sec_sub")
CIK = json.loads(Path(r"F:\listed-company-data\data\sec\company_tickers.json").read_text(encoding="utf-8"))
tm = {v["ticker"]: str(v["cik_str"]).zfill(10) for v in CIK.values()}
inv = pd.DataFrame(json.loads((REPO / "data" / "us_ai_inventory.json").read_text(encoding="utf-8")))
tickers = [t for t in inv["ticker"] if not str(t).endswith("-PC")][:60]
layer_map = dict(zip(inv["ticker"], inv["layer"]))

CONCEPTS = {
    "revenue": ["Revenues", "RevenueFromContractWithCustomerExcludingAssessedTax", "SalesRevenueNet"],
    "cogs": ["CostOfRevenue", "CostOfGoodsAndServicesSold", "CostOfGoodsSold"],
    "gross": ["GrossProfit"],
    "rnd": ["ResearchAndDevelopmentExpense"],
    "sga": ["SellingGeneralAndAdministrativeExpense"],
    "op": ["OperatingIncomeLoss"],
    "interest": ["InterestExpense", "InterestExpenseDebt"],
    "tax": ["IncomeTaxExpenseBenefit"],
    "net": ["NetIncomeLoss"],
    "assets": ["Assets"],
    "current_assets": ["AssetsCurrent"],
    "cash": ["CashAndCashEquivalentsAtCarryingValue", "CashCashEquivalentsRestrictedCashAndRestrictedCashEquivalents"],
    "receivables": ["AccountsReceivableNetCurrent", "AccountsReceivableNetCurrentAndNoncurrent"],
    "inventory": ["InventoryNet"],
    "ppe": ["PropertyPlantAndEquipmentNet"],
    "goodwill": ["Goodwill"],
    "intangibles": ["IntangibleAssetsNetExcludingGoodwill"],
    "liabilities": ["Liabilities"],
    "current_liab": ["LiabilitiesCurrent"],
    "ltd": ["LongTermDebtNoncurrent", "LongTermDebt", "LongTermDebtAndCapitalLeaseObligations"],
    "equity": ["StockholdersEquity", "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest"],
    "ocf": ["NetCashProvidedByUsedInOperatingActivities"],
    "capex": ["PaymentsToAcquirePropertyPlantAndEquipment", "PaymentsToAcquireProductiveAssets"],
    "sbc": ["ShareBasedCompensation"],
    "buyback": ["PaymentsForRepurchaseOfCommonStock"],
    "dividends": ["PaymentsOfDividendsCommonStock", "PaymentsOfDividends"],
    "da": ["DepreciationDepletionAndAmortization", "DepreciationAndAmortization"],
}


def vals_for(facts, keys, year):
    for k in keys:
        try:
            arr = facts["facts"]["us-gaap"][k]["units"]["USD"]
        except Exception:
            continue
        cand = [v for v in arr if str(v.get("end", "")).startswith(str(year)) and v.get("form", "").startswith("10-K") and v.get("fp") == "FY"]
        if cand:
            return cand[-1]["val"]
    return None


rows = []
missing = []
for tk in tickers:
    cik = tm.get(tk)
    if not cik:
        missing.append(tk); continue
    fp = FACTS / f"{cik}.json"
    if fp.exists():
        facts = json.loads(fp.read_text(encoding="utf-8"))
    else:
        try:
            import urllib.request
            req = urllib.request.Request(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{cik}.json",
                                         headers={"User-Agent": "research-agent contact@example.com"})
            with urllib.request.urlopen(req, timeout=60) as r:
                facts = json.loads(r.read().decode())
            fp.write_text(json.dumps(facts), encoding="utf-8")
        except Exception as e:
            missing.append(tk); continue
    per_year = []
    for y in range(2018, 2027):
        rec = {"ticker": tk, "layer": layer_map.get(tk), "fy": y}
        anyv = False
        for name, keys in CONCEPTS.items():
            v = vals_for(facts, keys, y)
            rec[name] = v
            anyv = anyv or (v is not None)
        if anyv and rec.get("revenue"):
            per_year.append(rec)
    rows.extend(per_year)

st = pd.DataFrame(rows)
num = [c for c in st.columns if c not in ("ticker", "layer", "fy")]
for c in num:
    st[c] = pd.to_numeric(st[c], errors="coerce")
# 派生指标
st["gross_margin"] = st["gross"] / st["revenue"]
st["rnd_pct"] = st["rnd"] / st["revenue"]
st["sga_pct"] = st["sga"] / st["revenue"]
st["op_margin"] = st["op"] / st["revenue"]
st["net_margin"] = st["net"] / st["revenue"]
st["capex_rev"] = st["capex"] / st["revenue"]
st["fcf"] = st["ocf"] - st["capex"].fillna(0)
st["fcf_asset"] = st["fcf"] / st["assets"]
st["sbc_pct"] = st["sbc"] / st["revenue"]
st["ocf_net"] = st["ocf"] / st["net"]
st["accruals"] = (st["net"] - st["ocf"]) / st["assets"]
st["current_ratio"] = st["current_assets"] / st["current_liab"]
st["quick_ratio"] = (st["cash"] + st["receivables"]) / st["current_liab"]
st["debt_equity"] = st["ltd"] / st["equity"]
st["net_cash"] = st["cash"] - st["ltd"]
st["dso"] = st["receivables"] / st["revenue"] * 365
st["dio"] = st["inventory"] / st["cogs"] * 365
st["ccc"] = st["dso"] + st["dio"]
st["asset_turnover"] = st["revenue"] / st["assets"]
st["equity_multiplier"] = st["assets"] / st["equity"]
st["roe"] = st["net"] / st["equity"]
st["payout"] = (st["buyback"].fillna(0) + st["dividends"].fillna(0)) / st["ocf"]
st["goodwill_assets"] = (st["goodwill"].fillna(0) + st["intangibles"].fillna(0)) / st["assets"]
st.to_csv(REPO / "data" / "us_multiyear_statements.csv", index=False, encoding="utf-8-sig")

# 分层年度中位数
cols = ["gross_margin", "rnd_pct", "sga_pct", "op_margin", "net_margin", "capex_rev", "fcf_asset", "sbc_pct", "ocf_net",
        "current_ratio", "debt_equity", "net_cash", "dso", "ccc", "asset_turnover", "roe", "accruals", "goodwill_assets"]
agg = st.groupby(["layer", "fy"])[cols].median().round(3).reset_index()
agg.to_csv(REPO / "data" / "us_multiyear_layer_medians.csv", index=False, encoding="utf-8-sig")
# 三个时点 common-size
snap = st[st["fy"].isin([2019, 2022, 2025])].groupby(["layer", "fy"])[
    ["gross_margin", "rnd_pct", "sga_pct", "op_margin", "net_margin", "capex_rev", "fcf_asset", "sbc_pct", "dso", "ccc"]
].median().round(3).reset_index()
snap.to_csv(REPO / "data" / "us_multiyear_snapshot.csv", index=False, encoding="utf-8-sig")

res = {"n_rows": int(len(st)), "n_tickers": int(st["ticker"].nunique()), "years": sorted(st["fy"].unique().tolist()),
       "layer_years": int(len(agg)), "missing": missing}
(D / "us_multiyear_analysis.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False)[:500])
print(snap.to_string(index=False)[:2000])
print(agg[agg["fy"].isin([2025])].round(3).to_string(index=False))
