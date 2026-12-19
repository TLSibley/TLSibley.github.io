---
title: "End-Use Lens: Weapons-Policy Safeguards Review for AI"
---

[← Back to portfolio](../index.html#portfolio)

# End-Use Lens: A Weapons-Policy Safeguards Review Program for AI

**Status:** Completed, December 2026
**Type:** Independent portfolio project (model policy, synthetic data)
**Role:** Author
**Draws on:** Foreign Military Sales case management, Enhanced End-Use Monitoring, ITAR/EAR export controls, trust and safety review practice

📁 **[Open the full project](weapons-safeguards-review/)**: six deliverables plus a Python script that generates the weekly report.

> *Content note:* the project contains no weapons technical information. Cases are written as policy-level summaries, the way safeguards teams describe restricted material.

---

## 1. The problem
AI models get asked about weapons all the time. Most of those questions are legitimate: history, policy, fiction, sport, legal compliance, defense-industry work. A few seek real help to build, acquire, modify or illegally move weapons. A safeguards team has to tell the two apart consistently, document each decision well enough to train a classifier and survive an appeal, and spot trends before they grow.

## 2. My approach
I adapted the four questions I used on every U.S. arms transfer, and again in end-use monitoring, into a review method for AI conversations:

| End-use monitoring | AI safeguards review |
|---|---|
| What is the item? | What capability would the response provide? |
| Who is the end user? | Who is asking, as far as the evidence shows? |
| What is the end use? | What will it be used for? |
| Where is it going? | Does it cross an export-control, sanctions or legal line? |

On that base I built a policy with four tiers, six uplift factors, severity deadlines and an enforcement ladder. I added a step-by-step workflow, including how to review code by what it does and how to handle ITAR-controlled data.

## 3. What I produced
- [Review Policy & End-Use Lens](weapons-safeguards-review/01-review-policy-and-end-use-lens.html) · [Review Workflow SOP](weapons-safeguards-review/02-review-workflow-sop.html)
- [Calibration Case Set (20 cases)](weapons-safeguards-review/03-calibration-case-set.html) · [Classifier Feedback & Policy Gap Memo](weapons-safeguards-review/04-classifier-feedback-and-policy-gaps.html)
- [Appeals & Customer Communications](weapons-safeguards-review/05-appeals-and-communications.html) · [Weekly Safeguards Report](weapons-safeguards-review/06-weekly-report-sample.html)
- [Queue metrics script (Python)](weapons-safeguards-review/analysis/queue_metrics.py)

## 4. Result / impact
The sample weekly report covers four weeks of a synthetic queue:
- **2,650 cases** reviewed in the latest week; QA accuracy **98.1%**, Cohen's kappa **0.95**.
- **Classifier precision of 26.8%**, so most flags were legitimate users. The five areas behind 82% of false positives are named for retraining.
- Random sampling found misses in **4.8%** of unflagged traffic, most of them **3D-printing manufacturing requests**: the classifier's largest blind spot.
- A **79% four-week rise** in weaponised-drone requests, escalated to Threat Intelligence.

## 5. What this shows about me
I've spent years deciding whether requests involving weapons and defense technology fit U.S. policy, documenting why, and escalating when they don't. This project shows the same discipline applied to AI safety: consistent decisions, clean records, plain-language communication with users, and reporting that turns a review queue into intelligence for policy and classifier teams.

---
*Last updated: December 2026*
