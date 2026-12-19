---
title: "Hiring Integrity: Stopping AI-Enabled Hiring Fraud"
---

[← Back to portfolio](../index.html#portfolio)

# Hiring Integrity in the Age of Deepfake Candidates

**Status:** Completed, December 2026
**Type:** Sibley Governance Group portfolio engagement (simulated client, synthetic data)
**Role:** Engagement lead and principal author
**Frameworks used:** NIST SP 800-171 Rev. 2, NIST CSF 2.0, NIST AI RMF 1.0, NIST SP 800-63A (identity proofing concepts), ISO/IEC 42001, DFARS 252.204-7012, CMMC

📁 **[Open the full engagement package](hiring-integrity/)**: eight deliverables plus a Python analysis you can rerun.

> *Simulated engagement.* Ashby Ridge Technologies, its AI hiring tools and every person named are fictional. The threat pattern is drawn from public U.S. government advisories and enforcement actions from 2025–2026. All figures are planning assumptions or synthetic data.

---

## 1. The problem
Fake job candidates now arrive with AI-written résumés, face-swapped video interviews, stolen U.S. identities and domestic "laptop farms." State-directed remote IT workers use these methods to get hired, draw salaries for a sanctioned regime and steal data.

In the scenario, a fictional 850-person DoD software subcontractor hires a remote DevSecOps engineer who isn't who he claims to be. Four AI hiring tools and two human interviewers rate him highly. He holds access for 50 days and opens CUI-marked files before the security team spots a remote-control device on his laptop.

## 2. My approach
I ran it as an eight-week consulting engagement built on one principle: **verify the identity, not the person.**

- **Threat brief** on the current fraud picture, with sources.
- **Pipeline assessment:** an inventory of the four AI hiring tools, an attack-surface map across 12 hiring stages, 15 rated findings, and a seven-domain maturity model.
- **Case reconstruction** showing how the fraud passed each checkpoint, and the signals that were there but missed.
- **Executive tabletop exercise** with six injects, including a manager proposing to screen out applicants with foreign degrees or accents.
- **Fairness testing of the fraud controls themselves**, because most companies' first reaction is to profile applicants who seem "foreign."

## 3. What I produced
- [Engagement Brief](hiring-integrity/00-engagement-brief.html) · [Threat Brief](hiring-integrity/01-threat-brief.html) · [Pipeline Assessment](hiring-integrity/02-hiring-pipeline-assessment.html) · [Case Review](hiring-integrity/03-case-review.html)
- [Tabletop & After-Action Report](hiring-integrity/04-tabletop-exercise.html) · [Control Framework (14 controls)](hiring-integrity/05-hiring-integrity-control-framework.html) · [Roadmap & Executive Brief](hiring-integrity/06-roadmap-and-executive-brief.html) · [Legal & Regulatory Considerations](hiring-integrity/07-legal-and-regulatory-considerations.html)
- [Fraud-control fairness analysis (Python)](hiring-integrity/analysis/fraud_control_fairness.py) and [results](hiring-integrity/analysis/results/fraud_control_results.html)

## 4. Result / impact
On 10,000 synthetic applicants:

| Screening design | Frauds caught (of 302) | Precision | Legitimate applicants flagged | Foreign-born vs U.S.-born false positives |
|---|---|---|---|---|
| "Red-flag" trait checklist | 218 | 11.8% | 1,627 | ~26× |
| Identity evidence only (adopted) | 292 | 37.3% | 491 | 1.7–1.9× |

- Checking the identity claim **caught more fraud with roughly a third of the false alarms** and far less discrimination risk.
- It still wasn't perfectly fair, so the roadmap sets a target (≤ 1.5×) and keeps measuring.
- 14 controls, each with a fairness, privacy or accessibility guardrail, mapped to NIST and ISO frameworks.

## 5. What this shows about me
This project brings together three parts of my career: HR leadership, defense intelligence and cybersecurity. It shows I can take a live threat, explain it to executives, design controls that hold up under security, anti-discrimination and privacy law at the same time, and back recommendations with evidence instead of instinct. It's also the model for a Sibley Governance Group service line: hiring integrity assessments, AI hiring tool governance, and executive tabletop exercises.

---
*Last updated: December 2026*
