[← Engagement overview](./) · [Portfolio](../../index.html#portfolio)

# 03 — Case Review: "Persona M"

**Client:** Ashby Ridge Technologies *(fictional)* · **Date:** 20 November 2026
**Prepared with:** Ashby Ridge Security Operations, Talent Acquisition, and the client's incident-response retainer
**Purpose:** Reconstruct how a fraudulent applicant passed every stage of the hiring pipeline, so controls target real failure points. This is a governance review, not a forensic report or a legal finding.

> The individual is referred to only as "Persona M." The identity used belonged to a real U.S. resident who was a victim of identity theft and is not implicated.

---

## 1. Summary

| Item | Detail |
|---|---|
| Role | Senior DevSecOps Engineer, fully remote, access to CI/CD pipelines and code repositories (some containing CUI) |
| Applied | 9 June 2026 via job board |
| Start date | 3 August 2026 |
| Detected | 22 September 2026, 14:10 ET — EDR alert: IP-KVM device and unapproved remote-access tool on company laptop |
| Contained | 22 September 2026, 16:45 ET — account disabled, device isolated |
| Days with access | 50 |
| Salary paid | ≈ $27,400 (two pay cycles), deposited to a fintech account opened under the stolen identity |
| Data at risk | Repository clone attempts on 2 projects; 41 files with CUI markings accessed on 19–22 Sept; exfiltration volume under forensic review |
| External reports | DoD cyber-incident report via DIBNet within 72 hours (24 Sept); prime contractor notified (23 Sept); FBI notified (23 Sept); OFAC voluntary self-disclosure under evaluation by counsel |

## 2. How Persona M passed each gate

| Stage | What happened | Why it worked | Signal that existed but was missed |
|---|---|---|---|
| Application | Résumé matched 94% of job-description terms; professional profile 8 months old with 61 connections | Generated résumés are designed to fit | Phone number had appeared on **two other** 2026 Ashby Ridge applications under different names (F-01) |
| ResuRank (AT-1) | Ranked 4th of 312 applicants | Rewards keyword fit | — |
| InterviewIQ (AT-2) | Scored 88/100 ("communication: strong") | Recorded responses; no liveness, no human review | Lip-sync lag visible on 2 of 6 answers when SGG reviewed the recording |
| CodeVerify (AT-3) | Scored 91st percentile | Test-taker never matched to the later interviewee | Webcam snapshot shows a different hairline and glasses from the later interview |
| Live interview 1 | Camera on; good technical answers | Interviewer untrained on face-swap artefacts | Candidate declined to turn head or move hand across face when asked about the background ("bandwidth") |
| Live interview 2 | Camera "broken"; audio only | Hiring manager under deadline pressure | Interviewer note: *"camera issues, ~3 sec delay, answers sounded read"* |
| Recruiter Copilot (AT-4) | Hiring packet summary: *"Strong technical depth; minor connectivity issues."* | Summary flattened the doubt; original notes not attached | The interviewer's concern disappeared from the decision record (F-06) |
| Background check | Clear | The identity was real — stolen | Address history did not include the shipping address later given |
| I-9 | Completed remotely through an "authorized representative" in Texas | Representative's identity not checked; DHS remote-examination option not used | Representative was 1,100 miles from the claimed residence in Georgia |
| Laptop shipment | Shipped to a Texas address | Address not checked against verified residence | Address later identified by law enforcement as a suspected laptop farm |
| Onboarding | Full repository access on day 1 | No probationary access tier | — |
| Days 1–50 | Logins via residential VPN; working hours consistent with a UTC+9 time zone; commits of uneven style | HR and SOC signals not connected | 3 "impossible-hours" anomalies routed to SOC queue, closed as "remote worker, flexible schedule" |

## 3. Root causes

| # | Root cause | Category |
|---|---|---|
| RC-1 | **No one verified that the applicant was the identity owner**, and no stage confirmed that the same person continued to the next | Identity assurance |
| RC-2 | **AI tools were trusted as gates** for a question (is this a real, single person?) they were never designed to answer | AI tool governance |
| RC-3 | **Generative AI summarisation removed human doubt** from the hiring record | AI tool governance |
| RC-4 | Equipment and access were provisioned on **unverified** data, with full privileges | Security / IT process |
| RC-5 | **HR and Security operated separate signal streams**; no shared definition of a suspicious new hire | Governance |
| RC-6 | Hiring-manager deadline pressure; no authority to pause an offer on integrity concerns | Culture / authority |

## 4. Response actions taken by the client (before SGG)

1. Account disabled; device remotely wiped after forensic image.
2. 72-hour DoD cyber-incident report filed; prime notified.
3. FBI notified; law-enforcement request honoured to preserve the shipping-address evidence.
4. Payroll stopped; bank notified; counsel evaluating sanctions disclosure.
5. Identity-theft victim notified through counsel.
6. All 2026 remote hires re-verified (see §5).

## 5. Look-back

SGG recommended a **look-back on all 2026 remote technical hires** using identity evidence only (live re-verification against government ID; shipping-address match; contact-detail de-duplication). Results:

| Population | Re-verified | Confirmed genuine | Unresolved | Confirmed fraudulent |
|---|---|---|---|---|
| Remote technical hires, Jan–Sept 2026 | 118 | 115 | 2 (one on medical leave; one contractor via agency — in progress) | 1 (Persona M) |

The look-back **did not** use nationality, accent, education country or citizenship status as screening criteria, and every employee was asked to complete the same steps.

## 6. Lessons that shaped the control design

- **Five AI and human checkpoints all rated the same fraudulent applicant highly.** More checkpoints did not add assurance because none of them tested identity.
- **The most useful signals were boring:** a reused phone number, a shipping address, a camera refusal, a time-zone pattern.
- **The interviewer had it right.** The process lost her doubt between the interview and the decision.
