[← Engagement overview](./) · [Portfolio](../../index.html#portfolio)

# 01 — Threat Brief: AI-Enabled Hiring Fraud

**Prepared for:** Ashby Ridge Technologies *(fictional)* · **By:** Sibley Governance Group · **Date:** 2 November 2026
**Bottom line up front:** Hiring is now an entry point for intrusion. Organised actors use stolen identities, AI-written applications, face-swap video and U.S.-based facilitators to get hired into remote technical roles, then collect salary, steal data, or sell access. Remote-heavy defense contractors that hold CUI are high-value targets.

---

## 1. Threat actors

| Actor | Goal | Typical method |
|---|---|---|
| **State-directed remote IT workers** (most documented: DPRK) | Revenue for a sanctioned regime; data theft; extortion | Stolen or synthetic U.S. identities; deepfake or proxy interviews; domestic "laptop farms"; subcontracting the actual work |
| Criminal fraud rings | Salary theft across multiple simultaneous jobs; access brokerage | Proxy interviewers; fabricated credentials; reused identities |
| Individual impostors | Get a job they could not pass on their own | Someone else interviews or takes the assessment; AI coaching during live interviews |
| Insider-recruitment operations | Plant an insider with access | Strong fake profile tailored to a specific job posting |

## 2. What changed in 2025–2026

- **Government warnings intensified.** The FBI and Justice Department have issued repeated public service announcements (May 2024, January 2025, July 2025 and later) describing remote IT workers who exfiltrated proprietary data and extorted employers. A July 2026 joint alert from the State Department, FBI and allied nations described operatives using AI across the full hiring and employment lifecycle.
- **Enforcement shows scale.** DOJ actions in 2025–2026 involved schemes reaching more than 100 employers; in October 2026 DOJ charged 14 people and executed operations at more than 40 suspected laptop farms in Texas, seizing nearly 190 devices.
- **Federal systems are not immune.** The FBI publicly disclosed in July 2026 that it had found a DPRK operative doing remote contract work inside an unnamed U.S. federal agency.
- **The work itself is being outsourced.** The FBI reports that operatives increasingly win jobs and then pay freelancers to do the work for a fraction of the salary — so good job performance is not evidence of a genuine employee.
- **Deepfake candidates are mainstream in recruiting.** Gartner projects that by 2028 one in four candidate profiles worldwide could be fake; 6% of surveyed candidates admitted to interview fraud. Recruiter surveys in 2026 report roughly one in five recruiters confirming a deepfake or identity swap in a video interview.

## 3. How the attack maps to a modern, AI-assisted hiring pipeline

| Pipeline stage | Attacker technique | Why AI tools can make it worse |
|---|---|---|
| Application | AI-generated résumé tuned to the job description; aged or purchased professional profiles | AI screeners reward keyword fit — exactly what a generated résumé optimises |
| Asynchronous video interview | Pre-recorded or face-swapped answers; scripted AI-generated responses | No live human to probe; scoring models measure delivery, not identity |
| Coding assessment | Proxy test-taker; AI assistance | Proctoring checks the session, not that the test-taker is the later employee |
| Live interview | Face-swap filters; "camera problems"; proxy interviewer; real-time AI coaching | Interviewers are not trained to test for liveness |
| Background check | A **real**, stolen identity passes — the check confirms the identity exists, not that it belongs to the applicant | — |
| I-9 / employment eligibility | Remote "authorized representative" who is a facilitator | — |
| Equipment shipping | Laptop sent to a reshipper or laptop farm | — |
| Onboarding / access | Remote-access tools and IP-KVMs; VPN chains; access to code and CUI | Generative-AI copilots may summarise interview notes in a way that adds confidence without adding evidence |

## 4. Indicators worth acting on (and ones that are not)

| Strong indicators — test the claim | Weak or unlawful indicators — avoid as decision factors |
|---|---|
| Identity document fails verification or does not match a live face | Foreign university degree |
| Same phone, email, bank account or address reused across applicants | Accent or non-native English |
| Laptop shipping address differs from verified residence, or is a freight forwarder | Name, perceived ethnicity or national origin |
| Network, device and time-zone telemetry inconsistent with claimed location | Citizenship status (except where a contract or law requires U.S. persons) |
| Refuses live, on-camera verification at any stage | Disability-related reasons for camera use or communication differences — accommodate instead |
| Remote-access software or IP-KVM detected on a corporate device | Gaps in employment |

## 5. Implications for Ashby Ridge

1. **Prime contractor trust and CUI obligations are at stake**, not just a bad hire. A fraudulent insider who touches CUI can trigger a 72-hour DoD cyber-incident report under DFARS 252.204-7012.
2. **Salary paid to a sanctioned-country worker creates sanctions exposure.** OFAC and DOJ have warned companies directly.
3. **The AI hiring tools need governance for a threat they were not designed for.** Vendors optimised them to find the best-fitting candidate, not to verify that the candidate exists.
4. **Over-correction is its own risk.** Blanket rules targeting foreign-born or foreign-educated applicants would violate anti-discrimination law and would catch little actual fraud (see [analysis](analysis/results/fraud_control_results.md)).

## Sources

- U.S. Department of Justice press releases on North Korean remote IT worker schemes (2025–2026)
- Skadden, *North Korean Remote IT Worker Fraud: Managing Insider Threat, Sanctions and Employment Risk* (June 2026)
- Holland & Knight, *Hidden in Plain Sight: Labor, Employment and Cybersecurity Risks* (August 2026)
- Critical Start threat advisory CS-SA-26-0801 (2026), summarising the July 2026 joint alert and FBI remarks
- National Law Review, *DOJ Makes Progress in Dismantling N. Korean IT Worker Fraud Scheme* (October 2026)
- HR Dive / Gartner candidate-fraud survey and prediction (July 2025); Pin 2026 recruiter survey
