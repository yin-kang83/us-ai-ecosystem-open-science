"""Analytical consolidation of the AI ecosystem.\n\nSanitized for the open-science release: absolute paths were replaced by\nROOT/OUT/DATA variables; set these at the top of the script.\n"""\n# -*- coding: utf-8 -*-
"""把美国 AI 生态视为单一分析主体：合并报表、内部交易抵消、系统级指标与情景。"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

REPO = Path(r"ROOT")
D = Path(r"OUT")
plt.rcParams["font.sans-serif"] = ["Microsoft YaHei", "SimHei", "DejaVu Sans"]
plt.rcParams["axes.unicode_minus"] = False

st = pd.read_csv(REPO / "data" / "us_multiyear_statements.csv", encoding="utf-8-sig")
val = pd.read_csv(REPO / "data" / "us_valuation_market.csv", encoding="utf-8-sig")

# ---------- 合并利润表/资产负债表/现金流（55 家加总） ----------
agg = st.groupby("fy").agg(
    n=("ticker", "nunique"), revenue=("revenue", "sum"), gross=("gross", "sum"), rnd=("rnd", "sum"),
    sga=("sga", "sum"), op=("op", "sum"), net=("net", "sum"), ocf=("ocf", "sum"), capex=("capex", "sum"),
    assets=("assets", "sum"), liabilities=("liabilities", "sum"), equity=("equity", "sum"),
    cash=("cash", "sum"), ltd=("ltd", "sum"), current_assets=("current_assets", "sum"),
    current_liab=("current_liab", "sum"), receivables=("receivables", "sum"), inventory=("inventory", "sum"),
    ppe=("ppe", "sum"), goodwill=("goodwill", "sum"), sbc=("sbc", "sum"), buyback=("buyback", "sum"),
    dividends=("dividends", "sum"), da=("da", "sum"), rpo=("rpo", "sum") if "rpo" in st.columns else ("net", "sum"),
).reset_index()
agg["fcf"] = agg["ocf"] - agg["capex"]
agg["op_margin"] = agg["op"] / agg["revenue"]
agg["net_margin"] = agg["net"] / agg["revenue"]
agg["capex_rev"] = agg["capex"] / agg["revenue"]
agg["fcf_rev"] = agg["fcf"] / agg["revenue"]
agg["funding_gap"] = agg["capex"] - agg["ocf"]
agg["debt_equity"] = agg["ltd"] / agg["equity"]
agg["net_cash"] = agg["cash"] - agg["ltd"]
agg["roe"] = agg["net"] / agg["equity"]
agg["ocf_net"] = agg["ocf"] / agg["net"]
agg.to_csv(REPO / "data" / "us_ecosystem_consolidated.csv", index=False, encoding="utf-8-sig")

# ---------- 内部交易抵消估计（来自利益转移图谱） ----------
ed = pd.read_csv(REPO / "data" / "us_value_transfer_edges.csv", encoding="utf-8-sig")
if "flow" not in ed.columns:
    ed["flow"] = ed["annual_bn"].fillna(ed["total_bn"] / 5.0)
REAL = set(ed["src"]) | set(ed["dst"])
pseudo = {"云厂商", "芯片/设备", "模型层", "数据中心", "软件/平台", "应用/终端", "外部资本", "软银/其他"}
ed["internal"] = (~ed["src"].isin(pseudo)) & (~ed["dst"].isin(pseudo))
REV_CH = {"算力采购", "算力服务", "算力租赁", "晶圆代工", "设备采购", "HBM存储", "数据中心设备",
          "电力供应", "数据中心租赁", "模型API", "云服务", "定制芯片", "资本开支-采购"}
internal_rev = ed[(ed["internal"]) & (ed["channel"].isin(REV_CH))]["flow"].sum()
internal_all = ed[ed["internal"]]["flow"].sum()
complete = agg[agg["n"] >= 50]
last = complete[complete["fy"] == complete["fy"].max()].iloc[0]
rev_bn = last["revenue"] / 1e9
ext_rev = rev_bn - internal_rev
summary = {
    "latest_fy": int(last["fy"]), "n_firms": int(last["n"]),
    "aggregate_revenue_bn": round(float(last["revenue"]) / 1e9, 1),
    "internal_revenue_eliminated_bn": round(float(internal_rev), 1),
    "external_revenue_bn": round(float(ext_rev), 1),
    "internal_share_pct": round(float(internal_rev / rev_bn * 100), 1),
    "op_margin": round(float(last["op_margin"]), 3), "net_margin": round(float(last["net_margin"]), 3),
    "capex_rev": round(float(last["capex_rev"]), 3), "fcf_rev": round(float(last["fcf_rev"]), 3),
    "funding_gap_bn": round(float(last["funding_gap"]) / 1e9, 1),
    "aggregate_assets_bn": round(float(last["assets"]) / 1e9, 1),
    "aggregate_equity_bn": round(float(last["equity"]) / 1e9, 1),
    "net_cash_bn": round(float(last["net_cash"]) / 1e9, 1),
    "debt_equity": round(float(last["debt_equity"]), 2),
    "sbc_bn": round(float(last["sbc"]) / 1e9, 1),
    "buyback_bn": round(float(last["buyback"]) / 1e9, 1),
    "internal_transfer_edges_bn": round(float(internal_all), 1),
}
# 市值与估值（55 家最新市值加总）
mcap = val["mcap_bn"].sum() if "mcap_bn" in val.columns else None
if mcap:
    summary["aggregate_mcap_bn"] = round(float(mcap), 1)
    summary["pe_aggregate"] = round(float(mcap) / (last["net"] / 1e9), 1) if last["net"] > 0 else None
    summary["p_fcf_aggregate"] = round(float(mcap) / (last["fcf"] / 1e9), 1) if last["fcf"] > 0 else None
    summary["p_s_aggregate"] = round(float(mcap) / (last["revenue"] / 1e9), 1)

# ---------- 图：合并主体趋势 ----------
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
ax = axes[0][0]
ax.plot(agg["fy"], agg["revenue"] / 1e9, marker="o", color="#2e86c1")
ax.set_title("合并收入（十亿美元）"); ax.grid(alpha=.3)
ax = axes[0][1]
ax.plot(agg["fy"], agg["op_margin"] * 100, marker="o", label="营业利润率", color="#e74c3c")
ax.plot(agg["fy"], agg["net_margin"] * 100, marker="s", label="净利率", color="#27ae60")
ax.set_title("合并利润率（%）"); ax.legend(); ax.grid(alpha=.3)
ax = axes[1][0]
ax.plot(agg["fy"], agg["capex_rev"] * 100, marker="o", label="capex/收入", color="#f39c12")
ax.plot(agg["fy"], agg["fcf_rev"] * 100, marker="s", label="FCF/收入", color="#8e44ad")
ax.set_title("资本开支与自由现金流（占收入%）"); ax.legend(); ax.grid(alpha=.3)
ax = axes[1][1]
ax.bar(agg["fy"], agg["funding_gap"] / 1e9, color="#7f8c8d")
ax.set_title("系统资金缺口：capex − OCF（十亿美元）"); ax.grid(alpha=.3, axis="y")
fig.suptitle("把美国 AI 生态视为单一主体：合并报表趋势（55 家加总，2019–2026）", fontsize=13)
fig.tight_layout(); fig.savefig(REPO / "charts" / "生态系统-合并趋势.png", dpi=180, bbox_inches="tight"); plt.close(fig)

# ---------- 情景：若 capex 增速放缓 / 收入放缓 ----------
base = agg[agg["fy"] == agg["fy"].max()].iloc[0]
scen = {}
for g in [0.0, -0.1, -0.2]:
    rev = last["revenue"] * (1 + g)
    scen[f"revenue_{int(g*100)}%"] = {"revenue_bn": round(float(rev) / 1e9, 1),
                                       "op_bn": round(float(last["op_margin"] * rev) / 1e9, 1)}
summary["scenarios"] = scen
layer25 = st[st["fy"] == int(last["fy"])].groupby("layer").agg(
    revenue=("revenue", "sum"), net=("net", "sum"), capex=("capex", "sum"), ocf=("ocf", "sum")).reset_index()
layer25["op_margin"] = (layer25["net"] / layer25["revenue"]).round(3)
layer25["share_rev"] = (layer25["revenue"] / layer25["revenue"].sum()).round(3)
layer25.to_csv(REPO / "data" / "us_ecosystem_layer_2025.csv", index=False, encoding="utf-8-sig")
summary["layer_2025"] = layer25.round(1).to_dict("records")
(D / "us_ecosystem_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(summary, ensure_ascii=False, indent=1)[:2000])
