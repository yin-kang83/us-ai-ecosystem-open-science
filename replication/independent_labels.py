"""8-K independent event labels (E9).\n\nSanitized for the open-science release: absolute paths were replaced by\nROOT/OUT/DATA variables; set these at the top of the script.\n"""\n# -*- coding: utf-8 -*-
"""E9 独立困境标签实验：8-K Item 1.03(破产)/3.01(退市)/2.04(违约触发) 三类独立事件 + 滞后/样本外复核。"""
import json, time, urllib.request, urllib.parse
from pathlib import Path

import numpy as np
import pandas as pd

REPO = Path(r"ROOT")
D = Path(r"OUT")
SUB = Path(r"DATA\sec_sub")
FACTS = Path(r"DATA\sec_facts")
SUB.mkdir(parents=True, exist_ok=True); FACTS.mkdir(parents=True, exist_ok=True)
UA = {"User-Agent": "research-agent contact@example.com"}

def get(url, timeout=45):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()

def efts_items(item, start, end, maxn=400):
    q = urllib.parse.quote(f'"{item}"')
    out = []
    for page in range(0, maxn, 10):
        url = (f"https://efts.sec.gov/LATEST/search-index?q={q}&forms=8-K&dateRange=custom"
               f"&startdt={start}-01-01&enddt={end}-12-31&from={page}")
        try:
            d = json.loads(get(url).decode())
        except Exception:
            break
        hits = d.get("hits", {}).get("hits", [])
        if not hits:
            break
        for h in hits:
            s = h.get("_source", {})
            for c in s.get("ciks", []):
                out.append({"cik": str(c).zfill(10), "date": s.get("file_date"),
                            "name": (s.get("display_names") or [""])[0]})
        time.sleep(0.2)
    return out

COHORTS = {
    "bankruptcy": "Item 1.03",
    "delisting": "Item 3.01",
    "default": "Item 2.04",
}
event_rows = []
for kind, item in COHORTS.items():
    hits = efts_items(item, 2015, 2026)
    hd = pd.DataFrame(hits).drop_duplicates(["cik", "date"])
    # 每家公司取最早事件
    ev = hd.groupby("cik").agg(first_date=("date", "min"), name=("name", "first")).reset_index()
    print(kind, "hits", len(hd), "unique cik", len(ev), flush=True)
    for _, r in ev.iterrows():
        event_rows.append({"cik": r["cik"], "event_date": r["first_date"], "kind": kind, "name": r["name"]})
evdf = pd.DataFrame(event_rows)

def fy_val(facts, concept, year):
    try:
        vals = facts["facts"]["us-gaap"][concept]["units"]["USD"]
    except Exception:
        return None
    cand = [v for v in vals if str(v.get("end", "")).startswith(str(year)) and v.get("form", "").startswith("10-K")]
    return cand[-1]["val"] if cand else None

rows = []
checked = 0
for _, r in evdf.iterrows():
    y = int(r["event_date"][:4])
    fp = FACTS / f"{r['cik']}.json"
    try:
        if fp.exists():
            facts = json.loads(fp.read_text(encoding="utf-8"))
        else:
            facts = json.loads(get(f"https://data.sec.gov/api/xbrl/companyfacts/CIK{r['cik']}.json").decode())
            fp.write_text(json.dumps(facts), encoding="utf-8")
            time.sleep(0.18)
    except Exception:
        continue
    rec = {"cik": r["cik"], "kind": r["kind"], "event_year": y, "name": r["name"]}
    for lag in [1, 2]:
        yy = y - lag
        ocf = fy_val(facts, "NetCashProvidedByUsedInOperatingActivities", yy)
        eq = fy_val(facts, "StockholdersEquity", yy) or fy_val(facts, "StockholdersEquityIncludingPortionAttributableToNoncontrollingInterest", yy)
        rev = fy_val(facts, "Revenues", yy) or fy_val(facts, "RevenueFromContractWithCustomerExcludingAssessedTax", yy)
        rec[f"ocf_{lag}"] = ocf; rec[f"eq_{lag}"] = eq; rec[f"rev_{lag}"] = rev
        rec[f"flag_{lag}"] = bool((ocf is not None and ocf < 0) or (eq is not None and eq < 0))
    rows.append(rec)
    checked += 1
    if checked % 25 == 0:
        print("checked", checked, flush=True)
ind = pd.DataFrame(rows)
ind.to_csv(REPO / "data" / "independent_distress_events.csv", index=False, encoding="utf-8-sig")
print("independent events with financials:", len(ind), ind["kind"].value_counts().to_dict(), flush=True)

# 命中率与样本外检验
from scipy import stats
res = {"n_events": int(len(ind)), "by_kind": {}}
base = 0.155
for kind, g in ind.groupby("kind"):
    d = {}
    for lag in [1, 2]:
        col = f"flag_{lag}"
        sub = g.dropna(subset=[col])
        if len(sub) == 0:
            continue
        k = int(sub[col].sum()); n = len(sub)
        d[f"lag{lag}"] = {"n": n, "k": k, "hit_rate": round(float(k / n), 3),
                          "p_vs_base": round(float(stats.binomtest(k, n, base, alternative="greater").pvalue), 4)}
    res["by_kind"][kind] = d
# 样本外：2015–2020 vs 2021–2026
oos = {}
for kind, g in ind.groupby("kind"):
    for label, sub in [("train_2015_2020", g[g["event_year"] <= 2020]), ("test_2021_2026", g[g["event_year"] >= 2021])]:
        d = sub.dropna(subset=["flag_1"])
        if len(d):
            oos[f"{kind}_{label}"] = {"n": len(d), "hit_rate": round(float(d["flag_1"].mean()), 3)}
res["out_of_sample"] = oos
(D / "independent_labels_results.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1)[:1800])
