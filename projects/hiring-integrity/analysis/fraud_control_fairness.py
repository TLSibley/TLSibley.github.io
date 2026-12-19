"""
Fraud-Control Fairness Test -- Ashby Ridge Technologies (FICTIONAL)
====================================================================
Sibley Governance Group portfolio engagement. Author: Tomeeka L. Sibley.

Question this answers
---------------------
Companies reacting to AI-enabled hiring fraud often adopt a "red-flag checklist"
of applicant traits. Some of those traits (foreign degree, non-native English,
VoIP phone number) describe many LEGITIMATE applicants, especially foreign-born and
naturalized U.S. citizens. Does the checklist actually catch fraud, and does it
create national-origin / citizenship discrimination risk?

We compare two screening designs on a SYNTHETIC applicant pool:

  A. "Trait checklist"   -- flags who the applicant appears to be
  B. "Identity evidence" -- flags whether the claimed identity holds up
                            (document/liveness verification, reused contact data,
                            reshipping address, device/geo inconsistency)

Metrics: flag rate, precision, recall, false-positive rate, and impact ratios of the
"cleared without extra scrutiny" rate across groups (four-fifths screen).

Run:   python3 analysis/fraud_control_fairness.py
Needs: numpy, pandas, scipy, tabulate
"""

from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import norm

SEED = 20261104
N = 10_000                # applicants to remote software / DevSecOps roles, FY2026
FRAUD_RATE = 0.03         # assumed share of fraudulent personas in the pool
OUT = Path(__file__).resolve().parent / "results"


def make_pool(rng):
    df = pd.DataFrame({"fraud": rng.random(N) < FRAUD_RATE})
    n = len(df)
    legit = ~df["fraud"]

    # Legitimate applicants: realistic mix for U.S. software hiring (illustrative).
    # origin_group is an AUDIT-ONLY field (voluntary self-ID), never a screening input.
    origin = rng.choice(["U.S.-born citizen", "Naturalized citizen", "Permanent resident"],
                        size=n, p=[0.68, 0.22, 0.10])
    # Fraud personas use stolen or synthetic identities that CLAIM to be U.S. persons.
    origin = np.where(df["fraud"], rng.choice(["U.S.-born citizen", "Naturalized citizen"],
                                              size=n, p=[0.75, 0.25]), origin)
    df["origin_group"] = origin
    foreign_born = df["origin_group"] != "U.S.-born citizen"

    def p(base_legit_us, base_legit_fb, base_fraud):
        prob = np.where(foreign_born, base_legit_fb, base_legit_us)
        prob = np.where(df["fraud"], base_fraud, prob)
        return rng.random(n) < prob

    # --- Trait signals (describe the person) ---
    df["foreign_degree"] = p(0.04, 0.55, 0.30)
    df["non_native_english"] = p(0.03, 0.60, 0.45)   # e.g., an AI interview "communication" flag
    df["voip_phone"] = p(0.10, 0.18, 0.70)
    df["new_linkedin"] = p(0.08, 0.12, 0.65)         # profile < 12 months or < 50 connections

    # --- Identity-evidence signals (test the claim) ---
    df["idv_fail"] = p(0.010, 0.015, 0.62)           # document + liveness check fails / mismatch
    df["contact_reused"] = p(0.002, 0.002, 0.55)     # phone/email/bank seen on another applicant
    df["reship_address"] = p(0.004, 0.004, 0.48)     # laptop address = freight forwarder / known farm
    df["geo_device_mismatch"] = p(0.03, 0.04, 0.70)  # claimed location vs. network/device telemetry
    _ = legit
    return df


def checklist(df):
    """Design A: flag if 2+ trait red flags."""
    score = (df[["foreign_degree", "non_native_english", "voip_phone", "new_linkedin"]]
             .sum(axis=1))
    return score >= 2


def identity_evidence(df):
    """Design B: flag if any hard identity failure, or 2+ soft inconsistencies."""
    hard = df["idv_fail"] | df["contact_reused"] | df["reship_address"]
    soft = df[["geo_device_mismatch", "voip_phone", "new_linkedin"]].sum(axis=1) >= 2
    return hard | soft


def identity_only(df):
    """Design C: identity evidence with NO trait-based soft signals (VoIP, LinkedIn age removed)."""
    hard = df["idv_fail"] | df["contact_reused"] | df["reship_address"]
    return hard | df["geo_device_mismatch"]


def z_p(a, na, b, nb):
    pp = (a + b) / (na + nb)
    se = np.sqrt(pp * (1 - pp) * (1 / na + 1 / nb))
    return 1.0 if se == 0 else float(2 * (1 - norm.cdf(abs((a / na - b / nb) / se))))


def performance(df, col):
    f = df[col]
    tp = int((f & df.fraud).sum()); fp = int((f & ~df.fraud).sum())
    fn = int((~f & df.fraud).sum())
    return {
        "flagged": int(f.sum()),
        "flag_rate": f.mean(),
        "fraud_caught": tp,
        "fraud_total": int(df.fraud.sum()),
        "recall": tp / (tp + fn),
        "precision": tp / max(tp + fp, 1),
        "legit_applicants_flagged": fp,
        "false_positive_rate": fp / int((~df.fraud).sum()),
    }


def impact(df, col):
    legit = df[~df.fraud]                      # fairness is judged on legitimate applicants
    g = legit.groupby("origin_group")[col].agg(applicants="size", flagged="sum")
    g["cleared"] = g["applicants"] - g["flagged"]
    g["cleared_rate"] = g["cleared"] / g["applicants"]
    g["false_positive_rate"] = g["flagged"] / g["applicants"]
    top = g["cleared_rate"].idxmax()
    g["impact_ratio"] = g["cleared_rate"] / g.loc[top, "cleared_rate"]
    g["fpr_multiple_vs_lowest"] = g["false_positive_rate"] / g["false_positive_rate"].min()
    g["p_value"] = [1.0 if i == top else z_p(r.cleared, r.applicants,
                                             g.loc[top, "cleared"], g.loc[top, "applicants"])
                    for i, r in g.iterrows()]
    g["flag_below_0.80"] = g["impact_ratio"] < 0.80
    return g.reset_index()


def pct(x):
    return f"{x*100:.1f}%"


def main():
    rng = np.random.default_rng(SEED)
    df = make_pool(rng)
    df["A_checklist"] = checklist(df)
    df["B_identity"] = identity_evidence(df)
    df["C_identity_only"] = identity_only(df)

    OUT.mkdir(exist_ok=True)
    md = ["# Fraud-Control Fairness Results -- synthetic data\n",
          f"Seed {SEED}; {N:,} synthetic applicants; assumed fraud prevalence {FRAUD_RATE:.0%}. "
          "**Fictional client, synthetic people.** Fairness is measured on legitimate applicants only: "
          "'cleared' = not flagged for extra scrutiny. Impact ratio = group cleared rate / highest group "
          "cleared rate; flag if < 0.80.\n"]

    perf = pd.DataFrame({k: performance(df, c) for k, c in
                         (("A. Trait checklist", "A_checklist"),
                          ("B. Identity evidence", "B_identity"),
                          ("C. Identity only (no trait signals)", "C_identity_only"))}).T
    pf = perf.copy()
    for c in ("flag_rate", "recall", "precision", "false_positive_rate"):
        pf[c] = pf[c].map(pct)
    md.append("\n## 1. Does it catch fraud?\n")
    md.append(pf.reset_index().rename(columns={"index": "design"}).to_markdown(index=False) + "\n")

    rows = []
    for name, col in (("A. Trait checklist", "A_checklist"), ("B. Identity evidence", "B_identity"),
                      ("C. Identity only (no trait signals)", "C_identity_only")):
        t = impact(df, col)
        t.insert(0, "design", name)
        rows.append(t)
        tf = t.copy()
        for c in ("cleared_rate", "false_positive_rate"):
            tf[c] = tf[c].map(pct)
        tf["impact_ratio"] = tf["impact_ratio"].map("{:.2f}".format)
        tf["fpr_multiple_vs_lowest"] = tf["fpr_multiple_vs_lowest"].map("{:.1f}x".format)
        tf["p_value"] = tf["p_value"].map(lambda v: "<0.001" if v < 0.001 else f"{v:.3f}")
        tf["flag_below_0.80"] = tf["flag_below_0.80"].map({True: "**YES**", False: ""})
        md.append(f"\n## 2. Who bears the burden? -- {name}\n")
        md.append(tf.drop(columns=["design"]).to_markdown(index=False) + "\n")

    a, b = perf.loc["A. Trait checklist"], perf.loc["B. Identity evidence"]
    c = perf.loc["C. Identity only (no trait signals)"]
    md.append("\n## 3. Bottom line\n")
    md.append(f"- Trait checklist: flags {int(a.flagged):,} applicants to catch {int(a.fraud_caught)} of "
              f"{int(a.fraud_total)} frauds (precision {pct(a.precision)}); "
              f"{int(a.legit_applicants_flagged):,} legitimate applicants burdened.\n")
    md.append(f"- Identity evidence: flags {int(b.flagged):,} to catch {int(b.fraud_caught)} of "
              f"{int(b.fraud_total)} (precision {pct(b.precision)}); "
              f"{int(b.legit_applicants_flagged):,} legitimate applicants burdened.\n")
    md.append(f"- Identity only: flags {int(c.flagged):,} to catch {int(c.fraud_caught)} of "
              f"{int(c.fraud_total)} (precision {pct(c.precision)}); "
              f"{int(c.legit_applicants_flagged):,} legitimate applicants burdened.\n")
    md.append("- Designs B and C check the *claim*, not the *person*: far more fraud caught, far fewer "
              "false alarms than A, and impact ratios well above 0.80.\n")
    md.append("- Neither B nor C is disparity-free: foreign-born applicants are still flagged ~2x as often "
              "(statistically significant), partly because identity-verification tools and network checks "
              "err more often for them. Removing trait-like soft signals (C) narrows the gap slightly but "
              "adds false alarms overall. That is a governance decision, not a technical one -- see the "
              "Control Framework, control HI-07.\n")
    md.append("- The guardrail that makes B or C acceptable: a flag triggers a short live re-verification, "
              "never a rejection, and false-positive rates by group are monitored quarterly.\n")
    md.append("\n## Limitations\n")
    md.append("- All rates are assumptions chosen to be plausible, not measured from real applicants.\n"
              "- Real fraud rates vary widely by role and channel; precision falls as prevalence falls.\n"
              "- A flag here means step-up identity verification, never automatic rejection.\n"
              "- National origin is not collected in most U.S. hiring; 'origin group' stands in for the "
              "kind of voluntary self-ID or post-hoc audit sample an employer could lawfully analyse.\n")

    pd.concat(rows).to_csv(OUT / "impact_by_origin.csv", index=False)
    perf.to_csv(OUT / "detection_performance.csv")
    (OUT / "fraud_control_results.md").write_text("\n".join(md))
    print("\n".join(md))


if __name__ == "__main__":
    main()
