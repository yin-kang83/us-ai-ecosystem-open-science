"""Oracle sustainability scorecard.\n\nSanitized for the open-science release: absolute paths were replaced by\nROOT/OUT/DATA variables; set these at the top of the script.\n"""\n# -*- coding: utf-8 -*-
"""Oracle 可持续性专门分析：经营/财务/资本/战略四维评分与趋势图。"""
import json
from pathlib import Path

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO = Path(r"ROOT")
D = Path(r"OUT")
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

st = pd.read_csv(REPO / "data" / "us_multiyear_statements.csv", encoding="utf-8-sig")
o = st[st["ticker"] == "ORCL"].sort_values("fy").copy()
panel = pd.DataFrame(json.loads((D / "us_ai_panel.json").read_text(encoding="utf-8")))
po = panel[panel["ticker"] == "ORCL"].copy()
po["fy"] = pd.to_datetime(po["fy"]).dt.year
po = po.sort_values("fy")
o = o.merge(po[["fy", "total_liab", "rpo"]], on="fy", how="left", suffixes=("", "_panel"))
o["fcf"] = o["ocf"] - o["capex"]
o["op_margin"] = o["op"] / o["revenue"]
o["fcf_margin"] = o["fcf"] / o["revenue"]
o["capex_rev"] = o["capex"] / o["revenue"]
o["rev_yoy"] = o["revenue"].pct_change()
last = o.iloc[-1]
# 维护性 capex 假设 = 8% 收入（L3；2019-2021 实际 capex/收入约 4-5%，取 8% 偏保守）
maint_capex = last["revenue"] * 0.08
core_fcf = last["ocf"] - maint_capex
growth_capex = last["capex"] - maint_capex
res = {
    "fy": int(last["fy"]),
    "revenue_bn": round(float(last["revenue"]) / 1e9, 1),
    "op_margin": round(float(last["op_margin"]), 3),
    "ocf_bn": round(float(last["ocf"]) / 1e9, 1),
    "capex_bn": round(float(last["capex"]) / 1e9, 1),
    "fcf_bn": round(float(last["fcf"]) / 1e9, 1),
    "capex_rev": round(float(last["capex_rev"]), 3),
    "maintenance_capex_assumed_bn": round(float(maint_capex) / 1e9, 1),
    "core_fcf_bn": round(float(core_fcf) / 1e9, 1),
    "growth_capex_bn": round(float(growth_capex) / 1e9, 1),
    "liabilities_bn": round(float(last["total_liab"]) / 1e9, 1),
    "equity_bn": round(float(last["equity"]) / 1e9, 1),
    "liab_assets": round(float(last["total_liab"] / last["assets"]), 3),
    "cash_bn": round(float(last["cash"]) / 1e9, 1),
    "interest_coverage": round(float(last["op"] / last["interest"]), 1),
    "rpo_bn": round(float(last["rpo"]) / 1e9, 1),
    "rpo_rev": round(float(last["rpo"] / last["revenue"]), 2),
    "dividends_bn": round(float(last.get("dividends") or 0) / 1e9, 2),
    "buyback_bn": round(float(last.get("buyback") or 0) / 1e9, 2),
    "shareholder_return_bn": round(float((last.get("dividends") or 0) + (last.get("buyback") or 0)) / 1e9, 2),
    "revenue_cagr_2018_2026": round(float((last["revenue"] / o.iloc[0]["revenue"]) ** (1 / (last["fy"] - o.iloc[0]["fy"])) - 1), 3),
}
# 可持续性评分（1-5，5=最可持续）
score = {
    "经营可持续（需求/客户）": {"score": 3.5, "reason": "RPO 638B、软件/支持现金流稳定；但 OpenAI 集中度≈47%"},
    "财务可持续（FCF/负债）": {"score": 2.0, "reason": "FCF -23.7B、capex/OCF 1.74、分红 5.8B>FCF，靠债务"},
    "资本结构可持续": {"score": 2.5, "reason": "负债/资产 83.5%、利息覆盖 4.5x、权益缓冲薄"},
    "竞争可持续": {"score": 3.0, "reason": "数据库/主权云有壁垒，但 OCI 规模落后 AWS/Azure/GCP"},
    "战略可持续（AI 押注）": {"score": 2.0, "reason": "Stargate/OpenAI 成败决定 capex 是否沉没"},
    "估值可持续": {"score": 1.5, "reason": "-70% 回撤、62% 波动率、PE 17x，市场按困境定价"},
}
overall = round(float(np.mean([v["score"] for v in score.values()])), 2)
res["scores"] = score
res["overall_score"] = overall
res["verdict"] = "中低（经营可维持、财务与战略不可持续；capex 纪律决定能否修复）"
(D / "oracle_sustainability.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")

# 图
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
ax = axes[0][0]
ax.bar(o["fy"], o["revenue"] / 1e9, color="#2e86c1", alpha=0.8, label="收入")
ax2 = ax.twinx(); ax2.plot(o["fy"], o["op_margin"] * 100, color="#e74c3c", marker="o", label="营业利润率")
ax.set_title("Oracle：收入与营业利润率"); ax.set_ylabel("收入（十亿）"); ax2.set_ylabel("%"); ax.grid(alpha=.25)
ax = axes[0][1]
ax.plot(o["fy"], o["ocf"] / 1e9, marker="o", label="OCF")
ax.plot(o["fy"], o["capex"] / 1e9, marker="s", label="capex")
ax.plot(o["fy"], o["fcf"] / 1e9, marker="^", label="FCF")
ax.axhline(0, color="#7f8c8d", lw=0.8); ax.set_title("现金流剪刀差（十亿）"); ax.legend(); ax.grid(alpha=.25)
ax = axes[1][0]
ax.plot(o["fy"], o["rpo"] / 1e9, marker="o", color="#8e44ad", label="RPO")
ax.set_title("剩余履约义务 RPO（十亿）"); ax.grid(alpha=.25)
ax = axes[1][1]
pr = pd.read_csv(REPO / "data" / "us_prices_adjusted.csv.gz", encoding="utf-8-sig", parse_dates=["date"])
p = pr[pr["ticker"] == "ORCL"].sort_values("date").set_index("date")["close_adj"]
ax.plot(p.index, p.values, color="#e67e22")
ax.axvline(pd.Timestamp("2025-09-10"), color="#c0392b", ls="--", lw=1)
ax.text(pd.Timestamp("2025-09-10"), p.max() * 0.95, " 3000亿合同公布", color="#c0392b", fontsize=9)
ax.set_title("股价（复权）：合同顶点 = 股价顶点"); ax.grid(alpha=.25)
fig.suptitle(f"Oracle 可持续性：综合评分 {overall}/5（{res['verdict']}）", fontsize=13)
fig.tight_layout(); fig.savefig(REPO / "charts" / "Oracle-可持续性.png", dpi=180, bbox_inches="tight"); plt.close(fig)
print(json.dumps({k: res[k] for k in ["revenue_bn", "op_margin", "fcf_bn", "core_fcf_bn", "growth_capex_bn", "liab_assets", "interest_coverage", "rpo_rev", "overall_score", "verdict"]}, ensure_ascii=False, indent=1))
