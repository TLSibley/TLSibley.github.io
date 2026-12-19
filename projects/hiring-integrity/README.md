[← Back to portfolio](../../index.html#portfolio) · [Case study summary](../hiring-integrity-case-study.html)

# Hiring Integrity in the Age of Deepfake Candidates

**A Sibley Governance Group engagement: stopping AI-enabled hiring fraud at a defense contractor without discriminating against legitimate applicants.**

*Tomeeka L. Sibley, Principal · Sibley Governance Group · December 2026*
*Fictional client, fictional vendors, synthetic data — see [ASSUMPTIONS.md](ASSUMPTIONS.md)*

---

## The problem

Fake job candidates now arrive with AI-written résumés, face-swapped video interviews, stolen U.S. identities and domestic "laptop farms." State-directed remote IT workers, most visibly from North Korea, use these methods to get hired, draw salaries for a sanctioned regime and steal data. U.S. law enforcement charged facilitators and raided dozens of laptop farms in 2026, and the FBI says the tactics keep evolving.

Most companies respond in one of two bad ways. They do nothing, or they start profiling applicants who seem "foreign." The first leaves the door open. The second breaks anti-discrimination law and, as this project shows, catches less fraud.

## The scenario

**Ashby Ridge Technologies** *(fictional)*, an 850-person DoD software subcontractor that handles CUI, hired a remote DevSecOps engineer who was not who he claimed to be. Four AI hiring tools and two human interviews rated him highly. He held access for 50 days and touched CUI-marked files before the SOC caught an IP-KVM on his laptop.

Sibley Governance Group was engaged to work out how this happened and fix the hiring pipeline.

## The engagement package

| # | Deliverable | What it shows |
|---|---|---|
| 00 | [Engagement Brief](00-engagement-brief.md) | Objectives, scope, 8-week approach, guiding principle |
| 01 | [Threat Brief](01-threat-brief.md) | Current threat picture, sourced; how attacks map to an AI-assisted pipeline; strong vs. unlawful indicators |
| 02 | [Hiring Pipeline Assessment](02-hiring-pipeline-assessment.md) | AI tool inventory, 12-stage attack-surface map, 15 rated findings, 7-domain maturity model |
| 03 | [Case Review](03-case-review.md) | Gate-by-gate reconstruction of how "Persona M" got through; root causes; identity-only look-back |
| 04 | [Tabletop & After-Action Report](04-tabletop-exercise.md) | 90-minute executive exercise, six injects, gaps and follow-ups |
| 05 | [Hiring Integrity Control Framework](05-hiring-integrity-control-framework.md) | 14 controls, each with a fairness/privacy/accessibility guardrail, mapped to NIST SP 800-171, CSF 2.0, AI RMF and ISO/IEC 42001 |
| 06 | [Roadmap & Executive Brief](06-roadmap-and-executive-brief.md) | One-page board brief, 30/90/180-day roadmap, recorded decision on fraud-signal design |
| 07 | [Legal & Regulatory Considerations](07-legal-and-regulatory-considerations.md) | Where security, sanctions, anti-discrimination, immigration, biometric and AI-hiring laws collide |
| ⚙ | [Fraud-control fairness analysis](analysis/fraud_control_fairness.py) · [results](analysis/results/fraud_control_results.md) | Python test of three screening designs for detection **and** disparate impact |

## The headline finding

| Screening design | Frauds caught (of 302) | Precision | Legitimate applicants flagged | Foreign-born vs U.S.-born false-positive rate |
|---|---|---|---|---|
| A. "Red-flag" trait checklist (foreign degree, accent, VoIP, new profile) | 218 | 11.8% | 1,627 | **~26×** |
| B. Identity evidence + soft signals | 297 | 45.4% | 357 | 2.1–2.7× |
| C. Identity evidence only *(adopted)* | 292 | 37.3% | 491 | 1.7–1.9× |

**Verify the identity, not the person.** Checking whether the identity claim holds up beats guessing from who the applicant appears to be. It catches more fraud with fewer false alarms and far less discrimination risk. It still isn't perfectly fair, so the framework keeps measuring.

## Run the analysis

```bash
pip install -r requirements.txt
python3 analysis/fraud_control_fairness.py
```

Fixed seed; every number in the documents is reproducible.

## How this maps to Sibley Governance Group services

| Service | What the client gets | In this repo |
|---|---|---|
| **Hiring Integrity Assessment** (4–6 weeks) | Pipeline attack-surface map, AI tool review, maturity score, prioritised findings | 01, 02 |
| **AI Hiring Tool Governance** | Inventory, risk assessment, vendor terms, bias testing of AI and fraud-detection tools | 02, 05 (HI-07, HI-14), analysis |
| **Incident Case Review** | Independent reconstruction a client can share with primes, boards or regulators | 03 |
| **Executive Tabletop Exercises** | Facilitated scenario, after-action report, follow-up tracker | 04 |
| **Control Design & Roadmap** | Framework-mapped controls with built-in fairness and privacy guardrails | 05, 06, 07 |

## Frameworks referenced

NIST SP 800-171 Rev. 2 · NIST Cybersecurity Framework 2.0 · NIST AI RMF 1.0 · NIST SP 800-63A (identity proofing concepts) · ISO/IEC 42001:2023 · DFARS 252.204-7012 · CMMC (32 CFR Part 170)

## About

**Tomeeka L. Sibley**, Principal, Sibley Governance Group. 25-year U.S. Army career, including Senior HR Officer and Defense Intelligence Agency cyber branch chief. M.S. Cybersecurity Strategy & Information Management (GWU); M.S. Human Resource Management (University of Oklahoma); M.S. International Relations & National Security Studies (NPS). CompTIA Security+.

[LinkedIn](https://www.linkedin.com/in/tlsibley/) · [Portfolio](https://tlsibley.github.io/) · sibleygovernance.com

## Disclaimer

Fictional client, vendors and people; synthetic data; not legal advice. Public threat information is summarised from cited government and law-firm sources. Any resemblance to real companies or products is unintended.

License: documents CC BY 4.0 · code MIT.
