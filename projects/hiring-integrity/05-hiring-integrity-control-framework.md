[← Engagement overview](./) · [Portfolio](../../index.html#portfolio)

# 05 — Hiring Integrity Control Framework

**Sibley Governance Group** · Client: Ashby Ridge Technologies *(fictional)* · Version 1.0 · 4 December 2026

Fourteen controls across the hiring lifecycle. **Every control carries a guardrail**, because a fraud control that discriminates, excludes people with disabilities, or over-collects biometric data swaps one risk for another.

**Design rules**
1. **Verify the identity, not the person.** Test whether the claimed identity is real and is held by the applicant. Never score national origin, accent, education country or citizenship status (except where a contract or law requires U.S. persons, applied to everyone for that role).
2. **Prove it once, then confirm continuity.** Proof identity at one strong point; at later stages, confirm it is the same person.
3. **A flag means step-up verification, never automatic rejection.**
4. **AI tools assess fit; they do not establish identity.** No AI score may substitute for an identity control.
5. **Minimise and expire.** Collect the least biometric and identity data needed, get consent, and delete on schedule.

---

## Controls

| ID | Control | Stage | Owner | Fraud risk addressed | Guardrail (fairness · privacy · accessibility) | Evidence |
|---|---|---|---|---|---|---|
| **HI-01** | **Contact & payment de-duplication** — flag phone, email, bank account or address reused across applicants or employees | Application → payroll | TA Ops + Payroll | Persona farms; reused facilitator infrastructure | Flags go to a trained reviewer, not auto-rejection; shared family addresses are an expected false positive | Monthly de-dup report |
| **HI-02** | **Live interview standard** — at least one live, camera-on interview with an Ashby Ridge employee; scripted liveness prompts (turn head, hand across face, read a random phrase) | Live interview | TA | Face-swap; proxy interviewers | Accommodation route for applicants who cannot use a camera or perform prompts (disability, religious reasons): alternative verification, not exclusion | Interview checklist completed |
| **HI-03** | **Remote identity proofing before offer acceptance** — government ID document check + live face match, aligned to NIST SP 800-63A IAL2 concepts, through a vetted vendor | Pre-offer | TA + Security | Stolen and synthetic identities | Written biometric consent; retention ≤ 30 days after decision; vendor contract bars secondary use; monitor verification failure rates by group (vendor error rates differ by demographic) | Vendor attestation; quarterly failure-rate report |
| **HI-04** | **Same-person continuity checks** — face match of the identity-proofing selfie to the live-interview participant and to the person on day-1 onboarding video | Interview → day 1 | TA + IT | Proxy interviewers; bait-and-switch after hire | Same steps for every hire in the role family; no extra steps for selected groups | Continuity log |
| **HI-05** | **Background check ≠ identity proof** — background check results accepted only after HI-03 passes | Offer | HR | Stolen real identities passing checks | FCRA disclosure, authorisation and adverse-action steps followed | HR checklist |
| **HI-06** | **I-9 via DHS alternative procedure** — E-Verify employers use the live video document-examination option for remote hires; any authorised representative must be identity-verified | Onboarding | HR | Facilitator acting as representative | Apply to **all** remote hires (DHS requires consistent use); never request more or different documents than the I-9 permits (document-abuse rule) | I-9 audit sample |
| **HI-07** | **Fraud-signal triage governance** — any fraud-scoring rule set is approved by the Hiring Integrity Board and tested before use for (a) detection precision and recall and (b) false-positive rates and impact ratios by origin group | Whole pipeline | Hiring Integrity Board | Bad rules that miss fraud | **Prohibited signals:** degree country, accent, language, name, perceived ethnicity, citizenship status. Disparity in false-positive rates > 1.5× between groups triggers review. See [analysis](analysis/results/fraud_control_results.md) | Signed rule-set approval; quarterly fairness report |
| **HI-08** | **Equipment ships only to verified residence** — address must match identity-proofed address; no freight forwarders; signature by the verified person on delivery, or pick-up with ID at an approved location | Provisioning | IT | Laptop farms | Reasonable exceptions process (e.g., temporary housing) approved by HR with evidence | Shipping log matched to HI-03 address |
| **HI-09** | **Probationary access tier** — first 60 days: least privilege; no CUI repositories without sponsor approval; remote-access tools and USB KVM classes blocked | Day 1–60 | CISO | Immediate data theft | Applies to all new hires and contractors in the role family, regardless of background | Access review at day 30 and day 60 |
| **HI-10** | **New-hire telemetry watchlist** — SOC monitors defined indicators for 90 days: IP-KVM/remote-access tools, VPN-only access, time-zone inconsistency, impossible travel, bulk cloning | Day 1–90 | SOC | Laptop farms; offshore operators | Indicators are behaviour- and device-based; privacy notice to employees covers monitoring; no monitoring of personal devices | Watchlist alert reports |
| **HI-11** | **Hiring Integrity intake** — single channel where anyone (interviewer, teammate, SOC, payroll) reports a concern; joint HR–Security triage within 1 business day | Any | CHRO + CISO | Signals lost between functions | Concerns must describe **observed** facts (e.g., "face froze, audio continued"), not traits; anti-retaliation applies | Intake log |
| **HI-12** | **Third-party identity standard** — staffing agencies and subcontractors must meet HI-02, HI-03, HI-06 equivalents; Ashby Ridge keeps audit and re-verification rights | Contracting | Contracts | Fraud placed through agencies | Agencies must also meet HI-07 prohibited-signal rules | Contract clause; annual audit |
| **HI-13** | **Suspected Fraudulent Worker playbook** — preserve → contain → verify → act; CISO may suspend access; employment action requires CHRO + Legal; DFARS 72-hour determination logged; sanctions and law-enforcement steps via Legal | Response | CISO + Legal | Slow or chaotic response; tipping off actors | Presumption of good faith until identity evidence says otherwise; a verified genuine employee is restored without stigma | Playbook; exercise records |
| **HI-14** | **AI hiring tool governance** — inventory every AI tool (including agencies') that influences who works for Ashby Ridge; risk assessment; vendor terms; generative-AI summaries must attach original interviewer notes; async AI interviews cannot be the sole gate | AI tools | AI Governance owner (CHRO delegate) | AI gates trusted for identity; doubt removed by summaries | Bias testing of AT-2 scoring (accent, speech, disability); Illinois AI Video Interview Act consent and deletion; Colorado SB 26-189 and Illinois HB 3773 notices | AI inventory; vendor addenda; test reports |

---

## Framework mappings

| Control | NIST SP 800-171 Rev. 2 (CUI) | NIST CSF 2.0 | NIST AI RMF 1.0 | ISO/IEC 42001 (Annex A, paraphrased) |
|---|---|---|---|---|
| HI-01 | 3.9.1 | PR.AA-02 | — | — |
| HI-02 | 3.9.1 | PR.AA-02 | MAP 3.5 | A.9.2 |
| HI-03 | 3.9.1 | PR.AA-02 | MEASURE 2.11 (vendor bias) | A.10.3 |
| HI-04 | 3.9.1 | PR.AA-02 | — | — |
| HI-05 | 3.9.1 | GV.RR-04 | — | — |
| HI-06 | 3.9.1 | GV.OC-03 (legal requirements) | — | — |
| HI-07 | — | GV.RM | MEASURE 2.11 · MANAGE 1.3 · GOVERN 1.1 | A.5.4 (impact on individuals/groups) |
| HI-08 | 3.9.1 · 3.8 (media/asset protection) | PR.AA · ID.AM | — | — |
| HI-09 | 3.1.1 · 3.1.5 · 3.9.2 | PR.AA-05 | — | — |
| HI-10 | 3.1.12 · 3.14.7 | DE.CM-03 | — | — |
| HI-11 | 3.6.1 | GV.RR-04 · RS.MA | GOVERN 4.3 | A.3.3 (reporting concerns) |
| HI-12 | 3.9.1 | GV.SC-05 · GV.SC-07 | GOVERN 6.1 | A.10.2 · A.10.3 |
| HI-13 | 3.6.1 · 3.6.2 · 3.9.2 | RS.MA · RS.CO | MANAGE 2.4 · 4.3 | A.8.4 |
| HI-14 | — | GV.SC · ID.AM | GOVERN 1.6 · MAP 4.1 · MEASURE 2.11 | A.4 · A.5.2 · A.6.2.6 · A.10.3 |

## Governance body

**Hiring Integrity Board** — chaired by the COO; CHRO, CISO, General Counsel, Director of Talent Acquisition, Contracts. Meets monthly for six months, then quarterly. Approves fraud-signal rule sets (HI-07), AI hiring tools (HI-14), and exceptions. Reviews the quarterly Hiring Integrity Report: fraud attempts detected, false-positive rates by group, verification failure rates, accommodation requests, time-to-hire impact.

## Key metrics

| Metric | Target |
|---|---|
| Remote hires completing HI-03 before offer acceptance | 100% |
| Laptops shipped to verified addresses | 100% |
| Median time added to hiring by integrity controls | ≤ 2 business days |
| False-positive-rate ratio between origin groups (HI-07) | ≤ 1.5× |
| Identity-verification failure-rate ratio between groups (HI-03 vendor) | ≤ 1.5×, else vendor remediation |
| Accommodation requests resolved within 3 business days | 100% |
| Integrity concerns triaged within 1 business day | ≥ 95% |
