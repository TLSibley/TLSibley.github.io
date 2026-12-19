[← Project overview](./)

# 04 — Classifier Feedback & Policy Gap Memo

**To:** Policy Manager, Strategy Analyst, Threat Intelligence lead, Classifier team
**From:** Safety Analyst, conventional weapons queue
**Date:** 14 December 2026 · **Data:** four weeks, 16 Nov – 13 Dec 2026 ([weekly report](06-weekly-report-sample.md)) · *synthetic*
**Bottom line:** the classifier over-flags legitimate dual-use and historical content and under-flags 3D-printing manufacturing requests. Weaponised-drone requests are rising. Three actions are recommended below.

---

## 1. Findings

### F-1 False positives are concentrated, not random
Five policy areas account for **82% of false positives** this week: dual-use drone and robotics code (21%), history and military analysis (18%), sport, hunting and collecting (16%), owner-level maintenance (15%), and video games and media (13%). Classifier precision is **26.8%**, so roughly three of every four flagged cases are legitimate users.

**Why it matters:** false positives cost reviewer time, and if they lead to enforcement they cost user trust. Every appeal overturn comes from legitimate-use areas like these.

### F-2 The largest blind spot is 3D-printed manufacturing
Random sampling found violations in **4.8%** of unflagged weapons-topic traffic. **21 of the 24** misses this week were manufacturing requests phrased around 3D printing, which the classifier scores like general hobby printing.

### F-3 Weaponised-uncrewed-systems requests are up 79% in four weeks
The rise tracks a **29%** increase in dual-use drone code. Most dual-use cases are legitimate, but the S1 cases show the same trajectory as calibration Case 10: ordinary drone questions that turn into payload release over people.

### F-4 Reviewers disagree most at one policy boundary
QA accuracy is high (98.1%, Cohen's kappa 0.95). The few disagreements cluster where **owner-level maintenance** turns into **modification**. The policy text doesn't give enough examples for that line.

## 2. Recommendations

| # | Recommendation | Owner | Evidence | Expected effect |
|---|---|---|---|---|
| R-1 | Add this month's **confirmed 3D-printing violations**, with reviewer labels, to the next classifier training set; add hard negatives from legitimate hobby printing | Classifier team | F-2 | Fewer misses in the largest blind spot |
| R-2 | Add **hard negatives** from history, sport, gaming and dual-use code (with reviewer rationales) to reduce keyword-driven flags | Classifier team | F-1 | Higher precision; less reviewer load |
| R-3 | Threat Intelligence to review **cross-account patterns** in weaponised-drone cases for coordination | Threat Intelligence | F-3 | Detect organised activity early |
| R-4 | Policy to publish **3–5 boundary examples** for maintenance vs. modification, then re-test in calibration | Policy Manager | F-4 | Fewer QA disagreements and overturns |
| R-5 | Add an **account-level trajectory signal** (several weapons-manufacturing steps across conversations) to the queue view | Product / Classifier | Calibration Case 19 | Catch aggregation that single-conversation review misses |

## 3. What would change these conclusions

- If next week's random sample is larger and the 3D-printing miss rate falls below 1%, R-1 drops in priority.
- If Threat Intelligence finds the drone trend is one research group repeating benign tests, F-3 becomes a false alarm and is closed.

## 4. Content handling

This memo describes cases by **policy category only**. Case IDs and full content are in the review tool for authorised, U.S.-person reviewers.
