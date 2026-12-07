"""Twin-structure matrix (requires an optional price panel).\n\nSanitized for the open-science release: absolute paths were replaced by\nROOT/OUT/DATA variables; set these at the top of the script.\n"""\n# -*- coding: utf-8 -*-
"""双生结构分析：配对依赖、暴露矩阵、股价相关性与传染模拟。"""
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

# 配对结构（L2/L3 估计；金额十亿美元）
pairs = [
    {"pair": "Oracle-OpenAI", "type": "对称双生", "a": "甲骨文", "b": "OpenAI",
     "a_dep": 0.45, "b_dep": 0.30, "equity_link": 0.0, "circular": 0.0,
     "note": "Oracle RPO 6,640 亿中 OpenAI 约 45%；OpenAI 算力依赖 Oracle/Stargate"},
    {"pair": "Microsoft-OpenAI", "type": "不对称双生", "a": "微软", "b": "OpenAI",
     "a_dep": 0.08, "b_dep": 0.40, "equity_link": 1.0, "circular": 0.5,
     "note": "微软投资 130 亿+Azure 2,500 亿合同；微软体量大、依赖低"},
    {"pair": "Amazon-Anthropic", "type": "不对称双生", "a": "亚马逊", "b": "Anthropic",
     "a_dep": 0.06, "b_dep": 0.35, "equity_link": 1.0, "circular": 0.5,
     "note": "亚马逊投资 130 亿+AWS 1,100 亿承诺；Anthropic 已上市、依赖下降"},
    {"pair": "Google-Anthropic", "type": "竞合双生", "a": "谷歌", "b": "Anthropic",
     "a_dep": 0.05, "b_dep": 0.30, "equity_link": 1.0, "circular": 0.3,
     "note": "谷歌投资+1,145 亿算力承诺；Gemini 与 Claude 直接竞争"},
    {"pair": "Nvidia-OpenAI", "type": "循环双生", "a": "英伟达", "b": "OpenAI",
     "a_dep": 0.10, "b_dep": 0.35, "equity_link": 1.0, "circular": 1.0,
     "note": "英伟达投资最高 1,000 亿；OpenAI 采购 GPU（投资→采购循环）"},
    {"pair": "AMD-OpenAI", "type": "循环双生", "a": "AMD", "b": "OpenAI",
     "a_dep": 0.25, "b_dep": 0.15, "equity_link": 0.5, "circular": 1.0,
     "note": "6GW/900 亿合作+认股权证；AMD 收入依赖度高"},
    {"pair": "Broadcom-Anthropic", "type": "不对称双生", "a": "博通", "b": "Anthropic",
     "a_dep": 0.10, "b_dep": 0.20, "equity_link": 0.3, "circular": 0.5,
     "note": "博通租赁 161 亿+可转债额度 420 亿"},
    {"pair": "CoreWeave-OpenAI", "type": "对称双生", "a": "CoreWeave", "b": "OpenAI",
     "a_dep": 0.60, "b_dep": 0.10, "equity_link": 0.0, "circular": 0.5,
     "note": "OpenAI 合同 224 亿；CoreWeave 高度依赖单一客户"},
]
df = pd.DataFrame(pairs)
df["twin_index"] = ((df["a_dep"] + df["b_dep"]) * 5 + df[["a_dep", "b_dep"]].min(axis=1) * 10
                     + df["equity_link"] * 1.0 + df["circular"] * 1.5).round(1)
df["asymmetry"] = (df["a_dep"] - df["b_dep"]).abs().round(2)
df.to_csv(REPO / "data" / "us_twin_structures.csv", index=False, encoding="utf-8-sig")

# 股价相关性（日收益，近 1 年）
prices = pd.read_csv(REPO / "data" / "us_prices_adjusted.csv.gz", encoding="utf-8-sig", parse_dates=["date"])
px = prices.pivot_table(index="date", columns="ticker", values="close_adj").sort_index()
tickers = ["ORCL", "NVDA", "MSFT", "AMZN", "GOOGL", "AMD", "AVGO", "META", "SPY"]
tickers = [t for t in tickers if t in px.columns]
ret = px[tickers].pct_change(fill_method=None).dropna()
corr = ret.corr().round(2)
corr.to_csv(REPO / "data" / "us_twin_correlations.csv", encoding="utf-8-sig")

# 图：相关性热力图
fig, ax = plt.subplots(figsize=(8, 6))
im = ax.imshow(corr.values, cmap="RdYlGn", vmin=-1, vmax=1)
ax.set_xticks(range(len(corr.columns))); ax.set_xticklabels(corr.columns, rotation=45)
ax.set_yticks(range(len(corr.index))); ax.set_yticklabels(corr.index)
for i in range(len(corr.index)):
    for j in range(len(corr.columns)):
        ax.text(j, i, f"{corr.values[i,j]:.2f}", ha="center", va="center", fontsize=7)
ax.set_title("AI 生态关键公司日收益相关性（近 1 年，复权价）")
fig.colorbar(im, ax=ax)
fig.tight_layout(); fig.savefig(REPO / "charts" / "双生结构-相关性.png", dpi=180, bbox_inches="tight"); plt.close(fig)

# 传染模拟：OpenAI 冲击（收入-30%/融资停）对各伙伴的收入/FCF 影响（L3 估计）
contagion = [
    {"partner": "甲骨文", "exposure_bn": 60.0, "partner_rev_bn": 67.4, "impact_pct": round(60.0 * 0.3 / 67.4 * 100, 1),
     "channel": "RPO 转化/收入"},
    {"partner": "英伟达", "exposure_bn": 20.0, "partner_rev_bn": 215.9, "impact_pct": round(20.0 * 0.3 / 215.9 * 100, 1),
     "channel": "GPU 采购"},
    {"partner": "AMD", "exposure_bn": 22.5, "partner_rev_bn": 34.6, "impact_pct": round(22.5 * 0.3 / 34.6 * 100, 1),
     "channel": "6GW 合作"},
    {"partner": "微软", "exposure_bn": 25.0, "partner_rev_bn": 318.0, "impact_pct": round(25.0 * 0.3 / 318.0 * 100, 1),
     "channel": "Azure 算力"},
    {"partner": "CoreWeave", "exposure_bn": 5.6, "partner_rev_bn": 8.0, "impact_pct": round(5.6 * 0.3 / 8.0 * 100, 1),
     "channel": "算力合同"},
]
cd = pd.DataFrame(contagion)
cd.to_csv(REPO / "data" / "us_twin_contagion.csv", index=False, encoding="utf-8-sig")

res = {"pairs": df.to_dict("records"), "correlation_pairs": {
    "ORCL_NVDA": float(corr.loc["ORCL", "NVDA"]), "ORCL_MSFT": float(corr.loc["ORCL", "MSFT"]),
    "NVDA_AMD": float(corr.loc["NVDA", "AMD"]), "MSFT_AMZN": float(corr.loc["MSFT", "AMZN"]),
    "GOOGL_AMZN": float(corr.loc["GOOGL", "AMZN"])}, "contagion": cd.to_dict("records")}
(D / "us_twin_results.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(df.round(2).to_string(index=False))
print(corr.to_string())
print(cd.to_string(index=False))
