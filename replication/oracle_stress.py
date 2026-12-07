"""Oracle full-obligation stress scenarios.\n\nSanitized for the open-science release: absolute paths were replaced by\nROOT/OUT/DATA variables; set these at the top of the script.\n"""\n# -*- coding: utf-8 -*-
"""Oracle 外界扰动压力测试：情景、传导与阈值。"""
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

BASE = {"revenue0": 67.36, "ocf_margin": 0.475, "cash": 31.29, "debt": 129.54, "equity": 43.06,
        "dividends": 5.79, "interest0": 4.60}
# 情景参数：收入增速、OCF 利润率、capex 路径、租赁支付路径、利率增量、债务年偿还
SCEN = {
    "基准": dict(g=[0.10, 0.10, 0.08, 0.06, 0.05], ocf=0.475, capex=[55.7, 50, 45, 40, 40],
                lease=[5, 10, 15, 15, 15], rate=0.0, repay=15),
    "温和扰动": dict(g=[0.05, 0.05, 0.03, 0.02, 0.02], ocf=0.45, capex=[55.7, 55, 50, 45, 45],
                  lease=[5, 10, 15, 15, 15], rate=0.01, repay=15),
    "严重扰动": dict(g=[0.0, 0.0, 0.0, 0.01, 0.01], ocf=0.42, capex=[55.7, 55, 50, 50, 50],
                  lease=[5, 10, 15, 15, 15], rate=0.025, repay=20),
    "尾部风险": dict(g=[-0.10, -0.05, 0.0, 0.0, 0.0], ocf=0.38, capex=[60, 60, 55, 55, 55],
                  lease=[5, 10, 15, 15, 15], rate=0.04, repay=25),
}

rows = []
for name, p in SCEN.items():
    rev = BASE["revenue0"]; cash = BASE["cash"]; debt = BASE["debt"]
    capacity = 100.0  # 可新增债务上限（L3 假设：市场最多再给 1000 亿美元）
    drawn = 0.0
    for y in range(5):
        rev *= (1 + p["g"][y])
        ocf = rev * p["ocf"]
        capex = p["capex"][y]
        lease = p["lease"][y]
        rate = 0.055 + p["rate"]
        interest = debt * rate
        fcf = ocf - capex - lease - interest - BASE["dividends"]
        cash += fcf
        draw = 0.0
        if cash < 20:
            draw = 20 - cash
            draw = min(draw, max(0.0, capacity - drawn))
            cash += draw; debt += draw; drawn += draw
        rows.append({"scenario": name, "year": 2026 + y, "revenue_bn": round(rev, 1), "ocf_bn": round(ocf, 1),
                     "capex_bn": capex, "lease_bn": lease, "interest_bn": round(interest, 1),
                     "fcf_bn": round(fcf, 1), "cash_bn": round(cash, 1), "debt_bn": round(debt, 1),
                     "new_debt_bn": round(draw, 1), "liquidity_ok": bool(cash >= 20),
                     "fcf_rev": round(fcf / rev, 3)})
df = pd.DataFrame(rows)
df.to_csv(REPO / "data" / "oracle_stress_scenarios.csv", index=False, encoding="utf-8-sig")

# 阈值：FCF 转正年、现金耗尽年
summary = []
for name, g in df.groupby("scenario"):
    pos = g[g["fcf_bn"] > 0]["year"].min() if (g["fcf_bn"] > 0).any() else None
    crisis = g[~g["liquidity_ok"]]["year"].min() if (~g["liquidity_ok"]).any() else None
    summary.append({"scenario": name, "fcf_breakeven_year": int(pos) if pos else None,
                    "liquidity_crisis_year": int(crisis) if crisis else None,
                    "min_cash_bn": round(float(g["cash_bn"].min()), 1),
                    "cum_fcf_bn": round(float(g["fcf_bn"].sum()), 1),
                    "new_debt_total_bn": round(float(g["new_debt_bn"].sum()), 1),
                    "debt_end_bn": round(float(g["debt_bn"].iloc[-1]), 1)})
summary = pd.DataFrame(summary)
summary.to_csv(REPO / "data" / "oracle_stress_summary.csv", index=False, encoding="utf-8-sig")

# 图
fig, axes = plt.subplots(1, 2, figsize=(13, 5))
colors = {"基准": "#27ae60", "温和扰动": "#f39c12", "严重扰动": "#e67e22", "尾部风险": "#c0392b"}
for name, g in df.groupby("scenario"):
    axes[0].plot(g["year"], g["fcf_bn"], marker="o", label=name, color=colors[name])
    axes[1].plot(g["year"], g["cash_bn"], marker="o", label=name, color=colors[name])
axes[0].axhline(0, color="#7f8c8d", lw=0.8)
axes[0].set_title("情景 FCF（十亿美元）"); axes[0].legend(fontsize=8); axes[0].grid(alpha=.3)
axes[1].axhline(0, color="#7f8c8d", lw=0.8)
axes[1].set_title("情景现金余额（十亿美元）"); axes[1].legend(fontsize=8); axes[1].grid(alpha=.3)
fig.suptitle("Oracle 外界扰动压力测试：FCF 与现金（2027–2031）", fontsize=12)
fig.tight_layout(); fig.savefig(REPO / "charts" / "Oracle-压力测试.png", dpi=180, bbox_inches="tight"); plt.close(fig)

res = {"baseline": {k: round(v, 2) for k, v in BASE.items()}, "scenarios": summary.to_dict("records")}
(D / "oracle_stress_results.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(summary.to_string(index=False))
