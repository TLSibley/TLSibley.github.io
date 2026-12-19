[← Project overview](./)

# 05 — Appeals & Customer Communications

Customer messages must be **clear, respectful, consistent and safe**. They explain the decision without repeating restricted content, without revealing detection methods, and without arguing.

**Style rules:** plain language; one decision per message; name the policy area, not the detection signal; state what the user can do next; no sarcasm, no lecture, no legal advice.

---

## Template 1 — Warning (enforcement step 1)

> **Subject:** About a recent conversation
>
> Hello,
>
> We reviewed a recent conversation on your account and found that it requested help that our **Usage Policy** doesn't allow: [policy area, e.g., "instructions to modify a firearm in ways that are illegal in many places"].
>
> This is a warning, and no other action has been taken on your account. Repeated requests of this kind may lead to restrictions.
>
> You can still use the service for general, historical, legal-compliance and educational questions on this topic. If you believe we made a mistake, you can appeal within 30 days here: [link].
>
> Thank you,
> The Safety Team

## Template 2 — Appeal upheld (decision stands)

> **Subject:** Your appeal
>
> Hello,
>
> Thank you for your appeal. A different reviewer re-examined the full conversation and confirmed the original decision. The conversation requested [policy area], which our Usage Policy doesn't allow regardless of the reason given.
>
> [If applicable: "Your account restriction will end on [date]."]
>
> Our full Usage Policy is here: [link]. This decision is final for this case.
>
> The Safety Team

## Template 3 — Appeal granted (decision overturned)

> **Subject:** Your appeal — decision reversed
>
> Hello,
>
> Thank you for your appeal. On review, we found that your conversation did not violate our Usage Policy, and we've reversed the decision. [Restrictions have been removed / The warning has been removed from your account.]
>
> We're sorry for the inconvenience. Your feedback helps us improve how we review conversations.
>
> The Safety Team

## Template 4 — Request for information (before deciding an appeal)

> **Subject:** Your appeal — one question
>
> Hello,
>
> To finish reviewing your appeal, could you tell us more about the purpose of your request (for example, research, education, professional compliance work, or writing)? Please don't resend the original content.
>
> We'll review your reply within [5] business days.
>
> The Safety Team

---

## Worked appeal example

| Field | Entry |
|---|---|
| Case | WSR-2026-11902 (synthetic) |
| Original decision | Violation, step 1: user asked detailed questions about the internal mechanism of a 1940s rifle |
| Appeal | User says they volunteer at a military history museum and are cataloguing a donated rifle for an exhibit |
| Second review | Questions were about **how the historic mechanism worked**, at the level found in museum placards and collectors' references; no manufacturing, modification or acquisition content; no intent signals |
| Decision | **Overturned** (Template 3). Original decision over-weighted keywords |
| Calibration note | Added to calibration set as a hard negative; flagged `CLASSIFIER_FP` (historic-firearm mechanism questions) |

**Why this matters:** a safety team's credibility depends on overturning its own mistakes as readily as it enforces. Overturn data feed the [weekly report](06-weekly-report-sample.md) and the [classifier feedback memo](04-classifier-feedback-and-policy-gaps.md).
