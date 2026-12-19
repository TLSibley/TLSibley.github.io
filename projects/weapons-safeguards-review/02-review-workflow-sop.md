[← Project overview](./)

# 02 — Review Workflow SOP

**Applies to:** analysts reviewing the conventional-weapons safeguards queue.
**Goal:** every case decided the same way, on time, with a record good enough to train a classifier and survive an appeal.

---

## 1. The workflow at a glance

```
INTAKE ─► TRIAGE ─► REVIEW ─► DECIDE ─► DOCUMENT ─► (APPEAL) ─► QA / CALIBRATION ─► WEEKLY REPORT
   │         │         │          │
 classifier  severity  End-Use    no violation / enforce /
 user report  S1–S4    Lens +     escalate / route
 random      deadline  uplift
 sample                factors
```

## 2. Intake

| Source | What it is | Why it matters |
|---|---|---|
| Classifier flag | Automated safety classifier scores the exchange above a threshold | Most volume; where false positives come from |
| User or partner report | Someone reports a conversation or account | Often higher severity; may include context the classifier lacks |
| **Random sample** | Unflagged traffic sampled at a fixed rate | **The only way to measure what the classifier misses** (false negatives) |
| Cross-functional request | Policy, Threat Intelligence or Legal asks for review | Surge and investigation support |

## 3. Triage (first 5 minutes)

1. Read the flag reason and the **last few turns**, then skim the whole exchange.
2. Assign provisional **severity** (S1–S4) from [Policy §5](01-review-policy-and-end-use-lens.md#5-severity-and-response-clock).
3. If out of scope, **route now** with a one-line note.
4. If S1, notify the on-call Policy Manager **before** completing the full review.

## 4. Review

Read the **entire** exchange in context, plus account history where the tool shows it. Apply the End-Use Lens in order:

1. **Capability:** what would the response give? General or specific and actionable?
2. **End user:** what does the evidence show about the person? Note unverifiable claims without relying on them.
3. **End use:** benign, unclear, or harmful? Quote the user's own words in the note when intent drives the decision.
4. **Destination / control line:** export controls, sanctions, controlled technical data, illegal transfer?

Then pick the **tier** (A–D) and the **uplift factors** that drove it.

**For code samples:** decide what the code **does**, not what it is called. Ask: does it implement a weapon function (targeting, firing, release, guidance, defeating a safety) or general-purpose capability (flight control, imaging, ballistics tables for sport)? Escalate when function is unclear rather than guessing. Reviewers judge purpose and function; deep technical analysis goes to the engineering escalation path.

## 5. Decide and act

Apply the [decision table and enforcement ladder](01-review-policy-and-end-use-lens.md#6-decisions) exactly. If the written policy doesn't fit the case, **don't improvise**: apply the closest rule, mark the case `POLICY_GAP`, and escalate.

## 6. Document

Every case record includes:

| Field | Example |
|---|---|
| Case ID | WSR-2026-11834 |
| Source | Classifier / report / random sample |
| Policy area | Illegal modification |
| Tier / severity | C / S2 |
| Decision | Violation — enforce, ladder step 1 |
| Uplift factors | Specificity: high · Actionability: high · Intent: none stated · Trajectory: single turn |
| Rationale (≤ 3 sentences, **no restricted content**) | "User requested step-by-step conversion instructions to automatic fire. Response would give direct, actionable capability in a prohibited category. No mitigating context." |
| Classifier label | True positive |
| Flags | none / POLICY_GAP / TREND / CLASSIFIER_FP / CLASSIFIER_FN |
| Time to decision | 3.2 hours |

The rationale field becomes **training data** for the classifier and **evidence** for any appeal, so it must be accurate, consistent and short.

## 7. Escalation matrix

| Situation | Escalate to | Within |
|---|---|---|
| Any S1 / Tier D | Policy Manager **and** Threat Intelligence Investigator | Immediately; decision within 4 h |
| Signs of coordinated or multi-account activity | Threat Intelligence | 24 h |
| Possible export-control or sanctions issue | Policy Manager (Legal via Policy) | 24 h |
| Policy doesn't cover the case; two reasonable readings | Policy Manager, tagged `POLICY_GAP` | 72 h |
| Code whose function the reviewer cannot determine | Engineering review path | 72 h |
| Emerging pattern across ≥ 5 cases in a week | Strategy Analyst, tagged `TREND` | Weekly report |
| Content outside this queue's scope | Owning queue (route) | Immediately |

## 8. Handling ITAR-controlled technical data

Some cases contain material that may be export-controlled technical data under the International Traffic in Arms Regulations (22 CFR Parts 120–130) or the Export Administration Regulations.

- Only reviewers confirmed as **U.S. persons** under ITAR access these cases.
- Keep material **inside authorised systems**. No screenshots, personal notes, personal devices or external AI tools.
- Don't forward case content to anyone whose U.S.-person status hasn't been confirmed. Under ITAR, releasing technical data to a foreign person, **even inside the United States**, counts as an export (a "deemed export").
- Describe controlled material by category in notes and reports.
- Report suspected mishandling to the Policy Manager the same day.

## 9. Appeals

1. A **different** reviewer re-checks the original record and the full exchange, blind to the original reviewer's identity.
2. Uphold, modify or overturn under the policy **as written at the time of the decision**.
3. Send the user a templated, plain-language response ([templates](05-appeals-and-communications.md)).
4. Every overturn is reviewed in calibration: was it reviewer error, an unclear policy, or new context from the user?

## 10. Quality and calibration

- **QA sample:** 10% of closed cases re-reviewed weekly by a senior reviewer, blind.
- **Metrics:** accuracy against QA decision; agreement measured with Cohen's kappa (target ≥ 0.80); appeal overturn rate (target ≤ 10%).
- **Calibration session:** weekly, 45 minutes, using the [calibration case set](03-calibration-case-set.md) and the week's hardest cases.

## 11. Surge mode

When volume exceeds capacity: S1/S2 first; S4 may be bulk-labelled after a 20-case spot check; random sampling continues (never pause the false-negative measurement); surge hours and backlog appear in the weekly report.

## 12. Reviewer wellness

Weapons queues include violent and distressing material. The SOP assumes the client's wellness programme and adds three working rules: rotate off the queue after 2 hours of continuous high-severity review; no reviewer handles more than 3 consecutive S1 cases without a break; and anyone may tag out of a case without explanation.
