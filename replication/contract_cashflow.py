"""Large-contract revenue-to-cash model.\n\nSanitized for the open-science release: absolute paths were replaced by\nROOT/OUT/DATA variables; set these at the top of the script.\n"""\n# -*- coding: utf-8 -*-
"""大额合同：收入→现金流传导模型（卖方 FCF/回本/NPV；买方外部资金依赖）。"""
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

# 合同：名称、买卖方、总额(十亿)、年限、卖方毛利率、卖方capex/收入、DSO(天)、买方外部融资占比
C = [
    ("Anthropic-谷歌", "Anthropic", "谷歌", 114.5, 5, 0.30, 0.20, 60, 0.70),
    ("Anthropic-亚马逊", "Anthropic", "亚马逊", 110.0, 5, 0.30, 0.25, 60, 0.70),
    ("Anthropic-微软", "Anthropic", "微软", 48.0, 5, 0.30, 0.20, 60, 0.70),
    ("Anthropic-博通(租赁)", "Anthropic", "博通", 16.1, 5, 0.35, 0.40, 60, 0.60),
    ("OpenAI-甲骨文", "OpenAI", "甲骨文", 300.0, 5, 0.20, 0.80, 60, 0.80),
    ("OpenAI-微软", "OpenAI", "微软", 250.0, 5, 0.30, 0.25, 60, 0.80),
    ("OpenAI-英伟达", "OpenAI", "英伟达", 100.0, 3, 0.50, 0.30, 45, 0.80),
    ("OpenAI-AMD", "OpenAI", "AMD", 90.0, 4, 0.35, 0.30, 45, 0.80),
    ("OpenAI-博通(定制)", "OpenAI", "博通", 80.0, 4, 0.40, 0.40, 45, 0.80),
    ("CoreWeave-OpenAI", "OpenAI", "CoreWeave", 22.4, 4, 0.25, 0.70, 45, 0.80),
]

rows = []
curves = {}
for name, buyer, seller, total, years, margin, capex_ratio, dso, ext_funding in C:
    annual = total / years
    # 卖方 capex：签约后前两年投入（提前建设），每年 capex = annual*capex_ratio*1.25
    capex_annual = annual * capex_ratio * 1.25
    rev, fcf, cum_fcf = [], [], []
    cum = 0.0
    for t in range(1, years + 1):
        r = annual
        cash_opex = r * (1 - margin)
        capex_t = capex_annual if t <= max(2, years // 2) else 0.0
        f = r - cash_opex - capex_t
        cum += f
        rev.append(r); fcf.append(f); cum_fcf.append(cum)
    cum_rev = sum(rev)
    payback = next((i + 1 for i, v in enumerate(cum_fcf) if v > 0), None)
    npv = sum(v / (1.10 ** (i + 1)) for i, v in enumerate(fcf))
    rows.append({"contract": name, "buyer": buyer, "seller": seller, "total_bn": total, "years": years,
                 "annual_bn": round(annual, 1), "seller_margin": margin, "capex_ratio": capex_ratio,
                 "dso_days": dso, "buyer_external_funding": ext_funding,
                 "cum_revenue_bn": round(cum_rev, 1), "cum_fcf_bn": round(cum_fcf[-1], 1),
                 "fcf_conversion": round(cum_fcf[-1] / cum_rev, 2), "payback_year": payback,
                 "npv10_bn": round(npv, 1),
                 "negative_fcf_years": int(sum(1 for v in fcf if v < 0)),
                 "risk_flag": ("回本晚于合同期" if payback is None else ("高 capex 压力" if fcf[0] < 0 else "正常"))})
    curves[name] = cum_fcf

df = pd.DataFrame(rows)
df.to_csv(REPO / "data" / "us_contract_cashflow.csv", index=False, encoding="utf-8-sig")

# 敏感性：毛利率 ±10pp、capex 比率 ±10pp
sens = []
for _, r in df.iterrows():
    for dm in [-0.1, 0.1]:
        for dc in [-0.1, 0.1]:
            annual = r["annual_bn"]; years = r["years"]
            margin = min(0.9, max(-0.5, r["seller_margin"] + dm)); cr = max(0, r["capex_ratio"] + dc)
            capex_annual = annual * cr * 1.25
            cum = 0
            for t in range(1, years + 1):
                capex_t = capex_annual if t <= max(2, years // 2) else 0
                cum += annual - annual * (1 - margin) - capex_t
            sens.append({"contract": r["contract"], "margin_delta": dm, "capex_delta": dc,
                         "cum_fcf_bn": round(cum, 1), "fcf_conversion": round(cum / (annual * years), 2)})
pd.DataFrame(sens).to_csv(REPO / "data" / "us_contract_cashflow_sensitivity.csv", index=False, encoding="utf-8-sig")

# 图：关键合同累计 FCF
fig, ax = plt.subplots(figsize=(10, 5.5))
for name in ["Anthropic-谷歌", "Anthropic-亚马逊", "OpenAI-甲骨文", "OpenAI-微软", "OpenAI-英伟达", "CoreWeave-OpenAI"]:
    v = curves[name]
    ax.plot(range(1, len(v) + 1), v, marker="o", label=f"{name}（{df[df.contract==name].iloc[0].fcf_conversion:.2f}×）")
ax.axhline(0, color="#7f8c8d", lw=0.8)
ax.set_xlabel("合同年"); ax.set_ylabel("累计自由现金流（十亿美元）")
ax.set_title("大额合同：收入→现金流传导（累计 FCF；括号为 FCF/收入）")
ax.legend(fontsize=8); ax.grid(alpha=.3)
fig.tight_layout(); fig.savefig(REPO / "charts" / "大额合同-现金流传导.png", dpi=180, bbox_inches="tight"); plt.close(fig)

# 转换率条形图
fig, ax = plt.subplots(figsize=(10, 4.5))
dd = df.sort_values("fcf_conversion")
ax.barh(dd["contract"], dd["fcf_conversion"], color=["#e74c3c" if x < 3 else "#27ae60" for x in dd["fcf_conversion"]])
ax.set_xlabel("累计 FCF / 累计收入（倍）"); ax.set_title("大额合同现金转化率（卖方视角，L2/L3 假设）")
ax.grid(axis="x", alpha=.3)
fig.tight_layout(); fig.savefig(REPO / "charts" / "大额合同-现金转化率.png", dpi=180, bbox_inches="tight"); plt.close(fig)

res = {"n_contracts": len(df), "contracts": df.to_dict("records"),
       "note": "收入按合同期直线摊销；卖方 capex 前两年投入；FCF=收入×毛利率−capex；买方外部融资占比为 L3 假设；NPV 折现率 10%"}
(D / "us_contract_cashflow.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(df.round(2).to_string(index=False))
