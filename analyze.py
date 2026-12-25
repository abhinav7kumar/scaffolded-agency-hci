"""Paired Baseline vs Scaffolded analysis. Run: python analyze.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from scipy.stats import wilcoxon

KEY = ["Participant_ID", "Condition"]
logs, survey = pd.read_csv("study_logs.csv"), pd.read_csv("survey.csv")
survey["TLX"] = survey[["Mental", "Physical", "Temporal", "Performance", "Effort", "Frustration"]].mean(axis=1)
logs["Refinements"] = logs.Slider_Adjust_Count + logs.Phrase_Cards_Inserted_Count
metrics = ["Time_Spent_Seconds", "Levenshtein_Edit_Distance", "AI_Text_Share", "Refinements"]
data = logs.groupby(KEY)[metrics].mean().join(survey.groupby(KEY)[["Ownership", "Anxiety", "TLX"]].mean(), how="inner")

rows = []
for m in data.columns:
    wide = data[m].unstack().dropna()
    if len(wide) < 6:
        raise SystemExit("Need at least 6 complete participants.")
    a, b = wide["Baseline"], wide["Scaffolded"]
    d = b - a
    rows.append(dict(Metric=m, N=len(wide), Baseline_median=a.median(), Scaffolded_median=b.median(),
                     p=wilcoxon(a, b).pvalue if d.any() else 1.0,
                     dz=d.mean() / d.std() if d.std() else 0.0))
res = pd.DataFrame(rows).sort_values("p").reset_index(drop=True)
res["p_holm"] = (res.p * (len(res) - res.index)).cummax().clip(upper=1)
res.round(4).to_csv("results.csv", index=False)
print(res.round(4).to_string(index=False))

fig, axes = plt.subplots(2, 4, figsize=(12, 6))
for ax, m in zip(axes.flat, data.columns):
    wide = data[m].unstack().dropna()
    ax.boxplot([wide["Baseline"], wide["Scaffolded"]])
    ax.set_xticks([1, 2], ["Baseline", "Scaffolded"])
    ax.set_title(m.replace("_", " "), fontsize=10)
axes.flat[-1].axis("off")
fig.tight_layout()
fig.savefig("figure_results.pdf")
