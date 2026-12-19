[← Engagement overview](./) · [Portfolio](../../index.html#portfolio)

# 06 — Roadmap & Executive Brief

**Client:** Ashby Ridge Technologies *(fictional)* · **Read-out:** 11 December 2026 · **Audience:** CEO, COO, CHRO, CISO, General Counsel; shareable with prime contractor

---

## Part A — Executive Brief (one page)

**What happened.** A fraudulent applicant using a stolen U.S. identity was hired as a remote DevSecOps engineer, held access for 50 days, was paid about $27,400, and accessed 41 CUI-marked files before the SOC contained the device. The DoD 72-hour report and prime notification were made on time.

**Why it happened.** Ashby Ridge's hiring pipeline, including four AI tools, was built to find the best-fitting candidate. Nothing in it verified that the candidate was the real owner of the identity, or that the same person appeared at each step. AI tools were treated as gates for a question they cannot answer.

**What we found.** 15 findings (5 critical). Maturity at Level 1 of 5 in six of seven domains. One fraud in 118 re-verified 2026 remote hires — low prevalence, high impact.

**What we recommend.** 14 controls built on one rule — *verify the identity, not the person* — that stop the techniques used in this case while protecting lawful applicants. Expected cost: ≤ 2 business days added to remote hiring; identity-proofing vendor fees; ~0.5 FTE for integrity triage.

**The trap to avoid.** A trait-based "red-flag list" (foreign degree, accent, VoIP number) flagged 26× more legitimate foreign-born applicants than U.S.-born applicants in our test, at 12% precision. Identity-evidence controls caught more fraud at three to four times the precision. *(Synthetic data; see analysis.)*

**Decisions needed from leadership today**

| # | Decision | Recommendation |
|---|---|---|
| 1 | Name an accountable executive for hiring integrity | COO, chairing a Hiring Integrity Board |
| 2 | Mandate identity proofing before offer acceptance for all remote and CUI-access roles | Approve |
| 3 | Approve a probationary access tier for all new hires | Approve |
| 4 | Formally prohibit trait-based fraud signals and stop the informal practice now | Approve (Legal concurs) |
| 5 | Require staffing agencies to meet Ashby Ridge's identity standard | Approve; contract amendments by Feb 2027 |

---

## Part B — Roadmap

### 0–30 days (by 10 January 2027) — Stop the bleeding

| ID | Action | Control | Owner |
|---|---|---|---|
| R-01 | Written instruction to TA: stop informal scrutiny of foreign-educated applicants; route concerns to the intake | HI-07, HI-11 | CHRO + GC |
| R-02 | Laptops ship only to verified addresses | HI-08 | IT |
| R-03 | Block remote-access tools and KVM device classes on new-hire endpoints | HI-09 | CISO |
| R-04 | Live, camera-on interview with scripted liveness prompts for every remote hire, with accommodation route | HI-02 | TA |
| R-05 | Stand up the Hiring Integrity intake and joint triage | HI-11 | CHRO + CISO |
| R-06 | Recruiter Copilot summaries must attach original interviewer notes | HI-14 | TA |
| R-07 | Holding-statement library (from tabletop) | HI-13 | Comms + Legal |

### 31–90 days (by 10 March 2027) — Build the controls

| ID | Action | Control | Owner |
|---|---|---|---|
| R-08 | Select identity-proofing vendor; require demographic error-rate data, consent flows, 30-day retention | HI-03 | Security + Procurement |
| R-09 | Same-person continuity checks interview → day 1 | HI-04 | TA + IT |
| R-10 | Switch remote I-9s to DHS alternative procedure | HI-06 | HR |
| R-11 | Contact and payment de-duplication across applicants and employees | HI-01 | TA Ops + Payroll |
| R-12 | Probationary access tier policy and IAM roles | HI-09 | CISO |
| R-13 | 90-day new-hire telemetry watchlist in SOC | HI-10 | SOC |
| R-14 | Suspected Fraudulent Worker playbook | HI-13 | CISO + GC |
| R-15 | Agency contract amendments | HI-12 | Contracts |
| R-16 | AI hiring tool inventory and risk assessments for AT-1 to AT-4 and agency tools; async AI interview no longer a sole gate | HI-14 | AI Governance owner |

### 91–180 days (by 10 June 2027) — Measure and tune

| ID | Action | Control | Owner |
|---|---|---|---|
| R-17 | First quarterly Hiring Integrity Report to the Board (detection, false-positive rates by group, verification failure rates, time-to-hire) | HI-07 | Board |
| R-18 | Bias test of InterviewIQ scoring (accent, speech, disability); decide retain, reconfigure or retire | HI-14 | AI Governance owner |
| R-19 | Close the false-positive gap: current identity-evidence design flags foreign-born applicants ~1.7–1.9× as often (target ≤ 1.5×); work with vendor on verification error rates | HI-03, HI-07 | Security + Vendor |
| R-20 | Audit one staffing agency against HI-12 | HI-12 | Contracts |
| R-21 | Prepare for Colorado SB 26-189 notices (Colorado applicants) | HI-14 | Legal |

### Annual
- Repeat tabletop with the prime contractor (November 2027).
- Re-assess maturity; target Level 3–4 across domains.

---

## Part C — Board decision recorded on fraud-signal design (HI-07)

| Option | Fraud caught (of 302) | Legit applicants flagged | Foreign-born vs U.S.-born false-positive ratio | Decision |
|---|---|---|---|---|
| A. Trait checklist | 218 | 1,627 | ~26× | **Rejected** — unlawful risk, poor detection |
| B. Identity evidence + soft signals | 297 | 357 | 2.1–2.7× | Not adopted — VoIP and profile-age signals act as trait proxies |
| C. Identity evidence only | 292 | 491 | 1.7–1.9× | **Adopted (interim)** — removes trait proxies; accepts 134 more step-up checks for 5 fewer catches; remaining gap tracked under R-19 |

*Synthetic data — [analysis/results/fraud_control_results.md](analysis/results/fraud_control_results.md).*
