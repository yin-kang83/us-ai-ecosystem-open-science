"""AUC/PR discriminant metrics (E16).\n\nSanitized for the open-science release: absolute paths were replaced by\nROOT/OUT/DATA variables; set these at the top of the script.\n"""\n# -*- coding: utf-8 -*-
"""E16 独立标签判别指标：AUC/PR/混淆矩阵 + 训练/测试基准率（回应豆包 P1-3 残余）。"""
import json
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score, average_precision_score, confusion_matrix

R = Path(r"ROOT")
D = Path(r"OUT")

ev = pd.read_csv(R / "data" / "independent_distress_events.csv", encoding="utf-8-sig", dtype={"cik": str})
ev = ev.dropna(subset=["flag_1"]).copy()
ev["y"] = 1
ev["flag"] = ev["flag_1"].astype(int)

panel = pd.read_csv(R / "data" / "us_multiyear_statements.csv", encoding="utf-8-sig")
neg = panel.dropna(subset=["ocf", "equity"]).copy()
neg["flag"] = ((neg["ocf"] < 0) | (neg["equity"] < 0)).astype(int)
neg["y"] = 0
neg["event_year"] = neg["fy"].astype(int) + 1  # 信号年 = 事件年前一年，便于分period
neg = neg[["flag", "y", "event_year"]]
pos = ev[["flag", "y", "event_year"]]
data = pd.concat([pos, neg], ignore_index=True)
data = data[data["event_year"].between(2016, 2026)]


def metrics(sub):
    y = sub["y"]; s = sub["flag"]
    auc = roc_auc_score(y, s)
    ap = average_precision_score(y, s)
    tn, fp, fn, tp = confusion_matrix(y, s, labels=[0, 1]).ravel()
    return {"n": int(len(sub)), "pos": int(y.sum()), "neg": int((1 - y).sum()),
            "sig_rate_pos": round(float(s[y == 1].mean()), 3),
            "sig_rate_neg": round(float(s[y == 0].mean()), 3),
            "auc": round(float(auc), 3), "pr_auc": round(float(ap), 3),
            "confusion": {"tp": int(tp), "fp": int(fp), "fn": int(fn), "tn": int(tn)},
            "precision": round(tp / max(tp + fp, 1), 3), "recall": round(tp / max(tp + fn, 1), 3)}


out = {"all": metrics(data),
       "train_2016_2020": metrics(data[data["event_year"] <= 2020]),
       "test_2021_2026": metrics(data[data["event_year"] >= 2021]),
       "base_rate_neg_train": round(float(data[(data["event_year"] <= 2020) & (data["y"] == 0)]["flag"].mean()), 3),
       "base_rate_neg_test": round(float(data[(data["event_year"] >= 2021) & (data["y"] == 0)]["flag"].mean()), 3),
       "note": "正样本=8-K独立事件（破产/违约/退市，事件前1年信号）；负样本=55家AI链公司年度（无8-K事件）；AUC为单变量二值信号；负样本非全市场，判别力为指示性"}
(D / "independent_discriminant_results.json").write_text(json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False, indent=1))
