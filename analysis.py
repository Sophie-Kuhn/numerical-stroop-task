"""analysis.py - bar charts like Fig. 2 of Dadon & Henik (2017).
Run from the project folder:  python analysis.py
Reads results.csv, saves figure.png (error rate and RT, N25 vs N75, one column per task).
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---- 1. Load the main trials only -------------------------------------------
df = pd.read_csv("results.csv")
df = df[df["phase"] == "main"].copy()

# ---- 2. Split neutral trials in two random halves: Nc and Nic ---------------
rng = np.random.default_rng(42)
df["cond"] = df["congruency"].map({"congruent": "C", "incongruent": "IC"})
for _, g in df[df["congruency"] == "neutral"].groupby(["subject_id", "proportion"]):
    idx = rng.permutation(g.index)
    df.loc[idx[: len(idx) // 2], "cond"] = "Nc"
    df.loc[idx[len(idx) // 2:], "cond"] = "Nic"

# ---- 3. Per participant: error rate (%) and mean RT of correct trials (ms) --
def summarise(g):
    return pd.Series({
        "error": 100 * (1 - g["correct"].mean()),            # misses count as errors
        "rt": g.loc[g["correct"], "response_time_ms"].mean(),
    })

per_subject = (df.groupby(["subject_id", "proportion", "cond"])
                 .apply(summarise, include_groups=False).reset_index())
# mean over ALL participants (physical + numerical pooled)
means = per_subject.groupby(["proportion", "cond"])[["error", "rt"]].mean()
print(means.round(1))

# ---- 4. Plot: a) error rate, b) reaction time --------------------------------
CONDS = ["C", "Nc", "Nic", "IC"]
COLORS = {"C": "#257de0", "Nc": "#b4b4b4", "Nic": "#7a7a7a", "IC": "#f47230"}
n = per_subject.subject_id.nunique()
fig, axes = plt.subplots(1, 2, figsize=(11, 4.5))

for ax, (measure, label, title) in zip(axes, [("error", "Error rate (%)", "a) Errors"),
                                              ("rt", "Reaction time (ms)", "b) Reaction times")]):
    for g, prop in enumerate(["N25", "N75"]):
        for i, cond in enumerate(CONDS):
            x = g + (i - 1.5) * 0.2
            ax.bar(x, means.loc[(prop, cond), measure], width=0.18,
                   color=COLORS[cond], label=cond if g == 0 else None)
            pts = per_subject[(per_subject.proportion == prop)
                              & (per_subject.cond == cond)][measure]
            ax.scatter([x] * len(pts), pts, color="black", s=12, zorder=3)   # one dot per participant
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["N25", "N75"])
    ax.set_ylabel(label)
    ax.set_title(f"{title} (n = {n})", loc="left")
    if measure == "rt":
        ax.set_ylim(400, None)       # RT axis does not start at 0
    ax.spines[["top", "right"]].set_visible(False)

axes[0].legend(frameon=False, ncol=4, loc="upper left")
plt.tight_layout()
plt.savefig("figure.png", dpi=200)
print("Saved figure.png")
plt.show()