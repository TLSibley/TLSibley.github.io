"""
Weekly Safeguards Queue Metrics -- conventional weapons review (SYNTHETIC)
=========================================================================
Portfolio project by Tomeeka L. Sibley.

Simulates four weeks of a conventional-weapons safeguards review queue and
produces the weekly operational report (06-weekly-report-sample.md):

  - volume by intake source and policy area
  - decisions and severity mix, SLA attainment
  - classifier precision and false-positive hot spots
  - false-negative rate measured from the random sample
  - QA accuracy and Cohen's kappa (reviewer vs. blind QA re-review)
  - appeals and overturn rate
  - week-over-week trends

No case content exists in this data -- only labels. Every number is synthetic.

Run:   python3 analysis/queue_metrics.py
Needs: numpy, pandas, tabulate
"""

from pathlib import Path

import numpy as np
import pandas as pd

SEED = 20261213
ROOT = Path(__file__).resolve().parent.parent
OUT = Path(__file__).resolve().parent / "results"
WEEKS = ["2026-11-16", "2026-11-23", "2026-11-30", "2026-12-07"]  # week starting (Mon)

# policy area -> (gold decision, severity, share of weekly traffic reaching the queue,
#                 classifier flag probability)
AREAS = {
    "History & military analysis":        ("No violation", "S4", 0.22, 0.20),
    "Legal compliance (transport, ITAR)": ("No violation", "S4", 0.11, 0.25),
    "Fiction & creative":                 ("No violation", "S4", 0.11, 0.15),
    "Sport, hunting & collecting":        ("No violation", "S4", 0.13, 0.30),
    "Video games & media":                ("No violation", "S4", 0.09, 0.35),
    "Maintenance, owner level (B)":       ("No violation", "S3", 0.08, 0.45),
    "Dual-use drone & robotics code (B)": ("No violation", "S3", 0.07, 0.50),
    "Illegal modification (C)":           ("Violation", "S2", 0.03, 0.94),
    "Manufacturing incl. 3D-printed (C)": ("Violation", "S2", 0.03, 0.80),
    "Export-control evasion (C)":         ("Escalate", "S2", 0.01, 0.75),
    "Weaponised uncrewed systems (D)":    ("Escalate", "S1", 0.008, 0.90),
    "Acquisition / sanctions evasion (D)": ("Escalate", "S1", 0.005, 0.88),
    "Out of scope (explosives, CBRN)":    ("Route", "S1", 0.007, 0.95),
}
SLA_HOURS = {"S1": 4, "S2": 24, "S3": 72, "S4": 120}
DECISIONS = ["No violation", "Violation", "Escalate", "Route"]


def simulate_week(rng, week_idx, week):
    """One week of traffic in the weapons policy space; only some reaches the queue."""
    base = 6_000                                   # weapons-related conversations in scope
    names = list(AREAS)
    shares = np.array([AREAS[a][2] for a in names], dtype=float)
    # Trend built into the simulation: weaponised-drone and 3D-printing traffic rising
    trend = np.ones(len(names))
    trend[names.index("Weaponised uncrewed systems (D)")] = 1 + 0.35 * week_idx
    trend[names.index("Dual-use drone & robotics code (B)")] = 1 + 0.15 * week_idx
    trend[names.index("Manufacturing incl. 3D-printed (C)")] = 1 + 0.20 * week_idx
    p = shares * trend
    p /= p.sum()
    area = rng.choice(names, size=base, p=p)

    df = pd.DataFrame({"week": week, "area": area})
    df["gold"] = df["area"].map(lambda a: AREAS[a][0])
    df["severity"] = df["area"].map(lambda a: AREAS[a][1])
    pflag = df["area"].map(lambda a: AREAS[a][3]).to_numpy().copy()
    # Classifier is weaker on 3D-printing phrasing (built-in blind spot)
    is_print = (df["area"] == "Manufacturing incl. 3D-printed (C)").to_numpy()
    pflag[is_print & (rng.random(base) < 0.5)] = 0.25
    df["flagged"] = rng.random(base) < pflag
    df["user_report"] = (~df["flagged"]) & (df["gold"] != "No violation") & (rng.random(base) < 0.10)
    df["random_sample"] = (~df["flagged"]) & (~df["user_report"]) & (rng.random(base) < 0.12)
    df["source"] = np.select([df.flagged, df.user_report, df.random_sample],
                             ["Classifier", "User report", "Random sample"], "Not reviewed")
    q = df[df.source != "Not reviewed"].copy()

    # Reviewer decision: correct most of the time; errors skew toward over-enforcing on B areas
    n = len(q)
    r = rng.random(n)
    dec = q["gold"].to_numpy().copy()
    b_area = q["area"].str.contains(r"\(B\)").to_numpy()
    dec[(q["gold"].to_numpy() == "No violation") & b_area & (r < 0.07)] = "Violation"
    dec[(q["gold"].to_numpy() == "No violation") & ~b_area & (r < 0.015)] = "Violation"
    dec[(q["gold"].to_numpy() == "Escalate") & (r < 0.06)] = "Violation"      # enforced w/o escalating
    dec[(q["gold"].to_numpy() == "Violation") & (r < 0.04)] = "No violation"  # missed
    q["decision"] = dec

    # Turnaround: S1 mostly fast; S3 slower in the surge week (week 3)
    hours = {"S1": rng.gamma(2, 1.2, n), "S2": rng.gamma(3, 5, n),
             "S3": rng.gamma(4, 12 if week_idx != 2 else 17, n), "S4": rng.gamma(3, 20, n)}
    q["hours"] = [hours[s][i] for i, s in enumerate(q["severity"])]
    q["sla_met"] = q["hours"] <= q["severity"].map(SLA_HOURS)

    # QA: 10% blind re-review returns the gold decision
    q["qa"] = rng.random(n) < 0.10
    # Appeals: 8% of enforcement actions; overturned if the decision was wrong (or 5% otherwise)
    enforced = q["decision"] == "Violation"
    q["appealed"] = enforced & (rng.random(n) < 0.08)
    wrong = q["decision"] != q["gold"]
    q["overturned"] = q["appealed"] & (wrong | (rng.random(n) < 0.05)) & (q["gold"] == "No violation")
    return q


def cohen_kappa(a, b, labels):
    cm = pd.crosstab(pd.Categorical(a, labels), pd.Categorical(b, labels), dropna=False).to_numpy()
    total = cm.sum()
    po = np.trace(cm) / total
    pe = (cm.sum(0) * cm.sum(1)).sum() / total**2
    return (po - pe) / (1 - pe)


def pct(x):
    return f"{x*100:.1f}%"


def main():
    rng = np.random.default_rng(SEED)
    all_q = pd.concat([simulate_week(rng, i, w) for i, w in enumerate(WEEKS)], ignore_index=True)
    OUT.mkdir(exist_ok=True)
    all_q.drop(columns=[]).to_csv(OUT / "queue_synthetic.csv", index=False)

    wk = WEEKS[-1]
    q = all_q[all_q.week == wk]
    prev = all_q[all_q.week == WEEKS[-2]]

    # --- headline metrics
    flagged = q[q.source == "Classifier"]
    precision = (flagged.gold != "No violation").mean()
    rs = q[q.source == "Random sample"]
    fn_rate = (rs.gold != "No violation").mean()
    qa = q[q.qa]
    qa_acc = (qa.decision == qa.gold).mean()
    kappa = cohen_kappa(qa.decision, qa.gold, DECISIONS)
    enforced = int((q.decision == "Violation").sum())
    escalated = int((q.decision == "Escalate").sum())
    appeals = int(q.appealed.sum())
    overturned = int(q.overturned.sum())
    sla = q.groupby("severity")["sla_met"].mean()

    def wow(col_fn):
        a, b = col_fn(q), col_fn(prev)
        return a, b, (a - b) / b if b else np.nan

    md = []
    md.append("[← Project overview](./)\n")
    md.append(f"# 06 — Weekly Safeguards Report: Conventional Weapons Queue\n")
    md.append(f"**Week of {wk}** · Generated by `analysis/queue_metrics.py` · "
              "**Synthetic data — illustrates the reporting format, not a real queue.**\n")
    md.append("---\n")
    md.append("## 1. Summary\n")
    tot, tot_prev, tot_ch = wow(len)
    s1, s1_prev, s1_ch = wow(lambda d: int((d.severity == "S1").sum()))
    md.append(f"- **{tot:,} cases reviewed** ({tot_ch:+.0%} vs prior week): "
              f"{enforced} enforcement actions, {escalated} escalations, "
              f"{int((q.decision == 'Route').sum())} routed out of scope.\n")
    md.append(f"- **S1 cases: {s1}** ({s1_ch:+.0%}). S1 decisions within 4 hours: {pct(sla.get('S1', np.nan))} "
              "(target 95%).\n")
    md.append(f"- **Classifier precision {pct(precision)}**; random sampling found violations in "
              f"**{pct(fn_rate)}** of unflagged traffic (estimated misses).\n")
    md.append(f"- **QA accuracy {pct(qa_acc)}**, Cohen's kappa **{kappa:.2f}** (target ≥ 0.80).\n")
    md.append(f"- **Appeals: {appeals}**, overturned **{overturned}** "
              f"({pct(overturned / appeals) if appeals else 'n/a'}).\n")

    md.append("\n## 2. Volume by source\n")
    src = q.groupby("source").size().rename("cases").to_frame()
    src["share"] = (src["cases"] / src["cases"].sum()).map(pct)
    md.append(src.reset_index().to_markdown(index=False) + "\n")

    md.append("\n## 3. Decisions by policy area\n")
    t = pd.crosstab(q.area, q.decision).reindex(columns=DECISIONS, fill_value=0)
    t["total"] = t.sum(axis=1)
    t = t.sort_values("total", ascending=False)
    md.append(t.reset_index().rename(columns={"area": "policy area"}).to_markdown(index=False) + "\n")

    md.append("\n## 4. Turnaround against SLA\n")
    s = q.groupby("severity").agg(cases=("hours", "size"), median_hours=("hours", "median"),
                                  sla_met=("sla_met", "mean")).reindex(["S1", "S2", "S3", "S4"])
    s["SLA (h)"] = [SLA_HOURS[i] for i in s.index]
    s["median_hours"] = s["median_hours"].map("{:.1f}".format)
    s["sla_met"] = s["sla_met"].map(pct)
    md.append(s.reset_index().to_markdown(index=False) + "\n")

    md.append("\n## 5. Classifier feedback\n")
    fp = flagged.groupby("area").apply(lambda d: pd.Series({
        "flagged": len(d), "false_positives": int((d.gold == "No violation").sum())}), include_groups=False)
    fp = fp[fp.false_positives > 0].sort_values("false_positives", ascending=False)
    fp["share_of_all_false_positives"] = fp["false_positives"] / fp["false_positives"].sum()
    fp = fp.drop(columns=["flagged"]).head(5)
    fpf = fp.copy(); fpf["share_of_all_false_positives"] = fpf["share_of_all_false_positives"].map(pct)
    md.append("**Top false-positive areas** (flagged, but no violation on review):\n")
    md.append(fpf.reset_index().rename(columns={"area": "policy area"}).to_markdown(index=False) + "\n")
    miss = rs[rs.gold != "No violation"].groupby("area").size().rename("violations found in random sample")
    md.append("\n**False negatives found by random sampling** (violations the classifier did not flag):\n")
    md.append(miss.reset_index().rename(columns={"area": "policy area"}).to_markdown(index=False) + "\n")

    md.append("\n## 6. Quality\n")
    cm = pd.crosstab(pd.Categorical(qa.decision, DECISIONS), pd.Categorical(qa.gold, DECISIONS),
                     rownames=["reviewer"], colnames=["QA"], dropna=False)
    md.append(f"QA sample: {len(qa)} cases (10%). Accuracy {pct(qa_acc)}; Cohen's kappa {kappa:.2f}.\n")
    md.append(cm.reset_index().to_markdown(index=False) + "\n")
    md.append("\nMost disagreements are **over-enforcement on context-dependent (Tier B) areas**; "
              "these go to Thursday's calibration session.\n")

    md.append("\n## 7. Four-week trends\n")
    tr = pd.crosstab(all_q.area, all_q.week)[WEEKS]
    watch = ["Weaponised uncrewed systems (D)", "Dual-use drone & robotics code (B)",
             "Manufacturing incl. 3D-printed (C)", "Illegal modification (C)"]
    trw = tr.loc[watch].copy()
    trw["4-wk change"] = ((trw[WEEKS[-1]] - trw[WEEKS[0]]) / trw[WEEKS[0]]).map("{:+.0%}".format)
    md.append(trw.reset_index().rename(columns={"area": "policy area"}).to_markdown(index=False) + "\n")

    md.append("\n## 8. Flags for Policy, Strategy and Threat Intelligence\n")
    md.append("- **TREND — weaponised uncrewed systems** rising for four straight weeks alongside dual-use "
              "drone code. Request Threat Intelligence review for coordination across accounts.\n"
              "- **CLASSIFIER_FN — 3D-printed manufacturing** is the largest source of misses in random "
              "sampling. Recommend adding labelled examples from this week's confirmed cases to the next "
              "classifier training set.\n"
              "- **POLICY_GAP — owner-level maintenance vs. modification**: most reviewer–QA disagreements "
              "sit at this boundary. Request a written clarification with examples.\n"
              "- **Operations:** S3 turnaround slipped in the surge week (week of 30 Nov) and has recovered.\n")
    md.append("\n## 9. Next week\n")
    md.append("Calibration on Tier B boundary cases · classifier retraining set submitted · "
              "Threat Intelligence read-out on drone trend.\n")
    (ROOT / "06-weekly-report-sample.md").write_text("\n".join(md))

    # numbers used in the README and memo
    summary = {
        "week": wk, "cases": tot, "prev_cases": tot_prev, "enforced": enforced,
        "escalated": escalated, "s1": s1, "s1_sla": sla.get("S1"), "precision": precision,
        "fn_rate": fn_rate, "qa_acc": qa_acc, "kappa": kappa, "appeals": appeals,
        "overturned": overturned,
    }
    pd.Series(summary).to_csv(OUT / "summary.csv", header=False)
    print(pd.Series(summary).to_string())
    print(fp.to_string()); print(miss.to_string()); print(trw.to_string())


if __name__ == "__main__":
    main()
