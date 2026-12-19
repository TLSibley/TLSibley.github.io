[← Back to portfolio](../../index.html#portfolio) · [Case study summary](../weapons-safeguards-review-case-study.html)

# End-Use Lens: A Weapons-Policy Safeguards Review Program for AI

**How I would review AI conversations, accounts and code about conventional weapons: decide consistently, document for classifiers and appeals, and report what the queue reveals.**

*Tomeeka L. Sibley · December 2026 · Portfolio project with synthetic data ([assumptions](ASSUMPTIONS.md))*

> **Content note:** this repository contains **no weapons technical information**. Cases are written as policy-level summaries, the way safeguards teams describe restricted material in notes and reports.

---

## Why I built this

For years I decided whether requests involving weapons and defense technology fit U.S. policy. I was Foreign Military Sales case manager for a $382 million portfolio, oversaw Enhanced End-Use Monitoring of controlled equipment at a U.S. Embassy, and led a DIA regional cyber branch. AI safeguards work asks the same question about AI conversations: **does this give someone meaningful help to build, get, modify or illegally move a weapon, and what does the policy say to do about it?**

This project shows that judgement applied to an AI safety queue.

## The core idea: the End-Use Lens

Every U.S. arms transfer is checked against four questions. The same four questions organise an AI safeguards review:

| End-use monitoring | AI safeguards review |
|---|---|
| What is the item? | What capability would the response provide? |
| Who is the end user? | Who is asking, as far as the evidence shows? (Claims are noted, never treated as verified.) |
| What is the end use? | What will it be used for? |
| Where is it going? | Does it cross an export-control, sanctions or legal line? |

## What's inside

| # | Deliverable | Job duty it demonstrates |
|---|---|---|
| 01 | [Review Policy & End-Use Lens](01-review-policy-and-end-use-lens.md) | Policy tiers, uplift factors, severity clocks, decisions, enforcement ladder |
| 02 | [Review Workflow SOP](02-review-workflow-sop.md) | Intake → triage → review → decide → document; code review; escalation matrix; **ITAR data handling**; surge; wellness |
| 03 | [Calibration Case Set (20 cases)](03-calibration-case-set.md) | Consistent decisions on hard cases: history vs. uplift, claimed authority, multi-turn drift, code function, export evasion, aggregation, routing |
| 04 | [Classifier Feedback & Policy Gap Memo](04-classifier-feedback-and-policy-gaps.md) | Flagging content to refine classifiers; spotting trends and policy gaps with Policy and Threat Intelligence |
| 05 | [Appeals & Customer Communications](05-appeals-and-communications.md) | Templates plus a worked appeal where the original decision is overturned |
| 06 | [Weekly Safeguards Report](06-weekly-report-sample.md) | Weekly operational reporting: volume, SLA, precision, misses, QA, appeals, trends |
| ⚙ | [Queue metrics script](analysis/queue_metrics.py) | Python that generates the weekly report from four weeks of synthetic queue labels |

## Headline numbers from the synthetic week

| Metric | Value |
|---|---|
| Cases reviewed | 2,650 (+6% week over week) |
| Classifier precision | 26.8%: most flags are legitimate users |
| Violations found in unflagged random sample | 4.8%, mostly 3D-printing manufacturing |
| QA accuracy / Cohen's kappa | 98.1% / 0.95 |
| Appeal overturn rate | 10.7% (3 of 28) |
| Weaponised-drone requests, 4-week change | +79% → escalated to Threat Intelligence |

## Run it

```bash
pip install -r requirements.txt
python3 analysis/queue_metrics.py
```

## Skills shown

Conventional weapons and export-control knowledge (FMS, end-use monitoring, ITAR/EAR) · policy enforcement with consistent documentation · code review for **function** · escalation judgement · trend and gap analysis · weekly operational reporting · plain-language customer communication · QA and calibration metrics · handling controlled data.

## About

**Tomeeka L. Sibley**: 25-year U.S. Army officer; FMS case manager ($382M, Iraq); Senior Security Assistance Advisor ($520M); End-Use Monitoring, U.S. Embassy Uruguay; DIA Pan-American Regional Cyber Branch Chief. Author of the ROE-AI governance framework. U.S. citizen; held TS/SCI through 2022.

[LinkedIn](https://www.linkedin.com/in/tlsibley/) · [Portfolio](https://tlsibley.github.io/)

*Model policy for demonstration. A client's own guidelines always govern. Not legal advice.*
