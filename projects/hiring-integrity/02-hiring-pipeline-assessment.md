[← Engagement overview](./) · [Portfolio](../../index.html#portfolio)

# 02 — Hiring Pipeline Assessment

**Client:** Ashby Ridge Technologies *(fictional)* · **Date:** 13 November 2026
**Method:** 14 stakeholder interviews, walk-through of 3 recent remote hires end to end, configuration review of 4 AI tools, vendor questionnaires (4 of 4 returned), policy and contract review.

---

## 1. Summary of findings

Ashby Ridge's pipeline was built to answer one question well: *"Is this the best-qualified applicant?"* It never asked a second question: *"Is this applicant who they say they are, and is it the same person at every step?"* Each AI tool did its job as designed. Nobody owned the gap between them.

| Rating | Count |
|---|---|
| 🔴 Critical | 5 |
| 🟠 High | 6 |
| 🟡 Medium | 4 |

## 2. AI hiring tool inventory

| ID | Tool *(fictional vendor)* | What it does | Decision influence | Identity assurance built in? | Governance before SGG |
|---|---|---|---|---|---|
| AT-1 | **ResuRank** résumé screener (in ATS) | Scores résumés vs job description; top 30% advanced | High — gate | None | Procured by TA; no risk review |
| AT-2 | **InterviewIQ** async video interview | Candidates record answers; AI scores "communication," "technical clarity," "confidence" | High — gate | None (face not matched to any ID) | No bias testing; Illinois AI Video Interview Act consent not configured |
| AT-3 | **CodeVerify** proctored assessment | Timed coding test; flags tab-switching | Medium | Webcam snapshot, not compared to ID | Security never consulted |
| AT-4 | **Recruiter Copilot** (enterprise generative AI) | Drafts outreach; summarises interviewer notes into a hiring packet | Indirect — shapes hiring-committee view | N/A | Covered by IT acceptable-use policy only |

## 3. Stage-by-stage attack-surface map

| # | Stage | Current practice | Fraud technique that works today | Finding | Rating |
|---|---|---|---|---|---|
| 1 | Posting & application | Public postings on job boards; no applicant identity data collected until offer | Mass AI-generated applications; reused contact details across personas | **F-01** No de-duplication of phone, email or payment details across applicants | 🟠 High |
| 2 | AT-1 résumé screen | Keyword/semantic match; auto-advance top 30% | Résumés generated from the job description score in the top percentile | **F-02** Screener optimises for "fit," which generated résumés maximise; no anomaly signal | 🟡 Medium |
| 3 | AT-2 async video interview | Recorded answers; AI score ≥ 70 advances | Pre-recorded or face-swapped responses; scripted answers | **F-03** A machine scores a recording no human has verified as a live person; also a disparate-impact and legal-consent risk (accent and "confidence" scoring) | 🔴 Critical |
| 4 | AT-3 coding test | Unverified test-taker | Proxy test-taker | **F-04** Test-taker never matched to later interviewee | 🟠 High |
| 5 | Live interviews (2 rounds) | Video calls; cameras "encouraged" | Face-swap; proxy interviewer; camera "broken" | **F-05** No liveness or same-person check; interviewers untrained on fraud indicators | 🔴 Critical |
| 6 | Hiring packet (AT-4) | Copilot summarises notes | Summaries smooth over red flags ("candidate had minor connectivity issues") | **F-06** Generative AI summaries remove interviewer doubt from the record; originals not attached | 🟡 Medium |
| 7 | Offer & background check | Third-party check after offer | Stolen real identity passes | **F-07** Background check treated as identity proof; it is not | 🔴 Critical |
| 8 | I-9 / E-Verify | Remote hires use any "authorized representative" | Facilitator acts as representative | **F-08** Ashby Ridge is enrolled in E-Verify but does not use DHS's alternative remote-examination procedure; representative identity unverified | 🟠 High |
| 9 | Equipment shipping | IT ships laptop to address given at offer | Reshipper / laptop farm address | **F-09** Shipping address not checked against verified residence | 🔴 Critical |
| 10 | Onboarding & access | Full repository access on day 1 for DevSecOps roles | Immediate access to code and CUI | **F-10** No probationary access tier; least privilege not applied to new hires | 🔴 Critical |
| 11 | First 90 days | Standard EDR; HR and SOC do not share signals | IP-KVM, remote-access tools, impossible-travel logins | **F-11** SOC alerts on "new hire" accounts not routed to HR; HR concerns not routed to SOC | 🟠 High |
| 12 | Staffing agencies | Agency attests to identity; Ashby Ridge does not verify | Fraud placed via agency | **F-12** Agency contracts have no identity-verification standard or audit right | 🟠 High |
| — | AI tool governance | No inventory, no risk review, no bias testing | — | **F-13** Four AI tools influence hiring with no owner, assessment or monitoring | 🟠 High |
| — | Fairness of fraud response | After the incident, TA began informally scrutinising foreign-educated applicants | — | **F-14** An informal "red-flag list" (foreign degree, accent, VoIP number) is creating national-origin and citizenship discrimination risk while catching little fraud | 🟡 Medium *(would be Critical if formalised)* |
| — | Accessibility | No accommodation route for liveness or camera requirements | — | **F-15** New identity controls could exclude applicants with disabilities | 🟡 Medium |

## 4. Maturity assessment — SGG Hiring Integrity Maturity Model

Levels: **1 Ad hoc** · **2 Defined** · **3 Implemented** · **4 Measured** · **5 Adaptive**

| Domain | What "good" looks like | Current | Target (12 months) |
|---|---|---|---|
| D1 Governance & ownership | Named executive owner for hiring integrity; HR–Security charter | 1 | 3 |
| D2 Identity assurance | Identity proofed once, then the same person confirmed at each stage | 1 | 4 |
| D3 AI hiring tool governance | Inventory, risk assessment, vendor terms, monitoring for every AI tool | 1 | 3 |
| D4 Fairness & legal guardrails | Fraud controls tested for disparate impact; accommodation route; consent and notice | 1 | 3 |
| D5 Insider-risk integration | HR and SOC share defined signals; new-hire access tiering | 1 | 3 |
| D6 Third parties | Agencies and AI vendors contractually bound to identity standards | 1 | 3 |
| D7 Response readiness | Playbook for suspected fraudulent employee; exercised annually | 2 | 4 |

```
D1 Governance       ■□□□□  →  ■■■□□
D2 Identity         ■□□□□  →  ■■■■□
D3 AI tools         ■□□□□  →  ■■■□□
D4 Fairness/legal   ■□□□□  →  ■■■□□
D5 Insider risk     ■□□□□  →  ■■■□□
D6 Third parties    ■□□□□  →  ■■■□□
D7 Response         ■■□□□  →  ■■■■□
```

## 5. What the client is doing right

- SOC detected and contained the intrusion within seven weeks of start date and within hours of the KVM alert.
- Ashby Ridge is already enrolled in E-Verify, which makes the DHS remote-examination option available.
- Leadership asked for an independent review rather than a quick fix — and asked specifically that the fix not discriminate.

## 6. Recommendations

See the [Control Framework](05-hiring-integrity-control-framework.md) for control-level design and the [Roadmap](06-roadmap-and-executive-brief.md) for sequencing.
