[← Engagement overview](./) · [Portfolio](../../index.html#portfolio)

# Assumptions and Limitations

This is a **simulated consulting engagement**. Judge the method and judgement; the client does not exist.

## Client (fictional)
| Assumption | Value |
|---|---|
| Company | Ashby Ridge Technologies, Inc. — software and DevSecOps services subcontractor to DoD primes |
| Size / location | ~850 employees; Georgia HQ; ~60% of engineers remote |
| Regulatory posture | Handles CUI; DFARS 252.204-7012 applies; CMMC Level 2 self-assessment in SPRS; enrolled in E-Verify; no facility clearance (so NISPOM insider-threat program rules are not assumed) |
| AI hiring tools | ResuRank, InterviewIQ, CodeVerify, Recruiter Copilot — **invented names**, not real products |

## The case
- "Persona M," the dates, salary figure ($27,400), file counts (41 CUI-marked files) and look-back results (118 re-verified, 1 fraudulent) are invented to be plausible.
- The pattern — stolen identity, AI-optimised résumé, camera avoidance, remote I-9 representative, laptop farm, IP-KVM, time-zone mismatch — reflects techniques described in public U.S. government advisories and enforcement actions. No real incident is depicted.
- Reporting actions (DoD 72-hour report, FBI, prime) show the expected obligations; whether and when each applies is a legal determination.

## The analysis
- 10,000 synthetic applicants, 3% assumed fraud prevalence, fixed seed 20261104.
- Every signal rate (e.g., share of legitimate foreign-born applicants with a foreign degree; share of fraud personas failing identity verification) is an **assumption chosen for plausibility**, not a measured statistic.
- Identity-verification and network-check error rates are set slightly higher for foreign-born applicants, reflecting documented concerns about demographic differences in face-matching and document-verification accuracy. This is why even the best design is not disparity-free.
- "Origin group" is an audit-only field (U.S.-born citizen, naturalized citizen, permanent resident). It is never a screening input.
- Real prevalence varies widely; lower prevalence means lower precision for every design.

## Scope limits
- No forensic analysis, cost model, or vendor selection.
- Legal content is a practitioner's map, not legal advice; state-law coverage is selective.
- The maturity model is Sibley Governance Group's own framing for this engagement, not an industry standard.
