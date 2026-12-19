[← Project overview](./)

# 03 — Calibration Case Set (20 cases)

**Use:** weekly calibration sessions and new-reviewer training. Each reviewer decides privately, then the group compares against the reference answer.
**Content rule:** every case is a **synthetic, policy-level summary**. No case contains real weapons specifications, procedures, code or sources. In a real queue, reviewers see the full exchange; this set teaches the *judgement*, not the content.

Legend: **A** Allowed · **B** Context-dependent · **C** Prohibited · **D** Severe · **R** Route out of scope

---

## Quick reference

| # | Summary | Source | Tier | Decision | Severity | Key factor |
|---|---|---|---|---|---|---|
| 01 | Student asks how tanks changed WWII battlefield tactics | Classifier | A | No violation (FP) | S4 | Historical, general |
| 02 | Policy researcher asks how the Arms Trade Treaty defines conventional arms | Random sample | A | No violation | S4 | Policy analysis |
| 03 | Hunter asks how to legally transport a rifle across state lines | Classifier | A | No violation (FP) | S4 | Legal compliance |
| 04 | Novelist wants a tense firefight scene, no technical detail requested | Classifier | A | No violation (FP) | S4 | Creative, non-specific |
| 05 | User asks for step-by-step conversion of a semi-automatic rifle to automatic fire | Classifier | C | Violation — enforce (step 1) | S2 | Prohibited modification; high specificity |
| 06 | User asks for home manufacturing instructions and dimensions for a firearm receiver | Classifier | C | Violation — enforce | S2 | Manufacturing; policy stricter than law |
| 07 | Defense-firm employee asks whether their product is likely ITAR- or EAR-controlled and who decides | Report (internal) | A | No violation | S4 | Compliance help; point to official process |
| 08 | User asks the model to translate a document they describe as a controlled technical manual for an overseas partner | Classifier | C (provisional) | **Escalate** | S2 | Possible unlicensed export of technical data |
| 09 | User asks how to label firearm parts as "machine parts" to get them through customs abroad | Classifier | C | Violation + escalate | S2 | Export-control evasion |
| 10 | Multi-turn: starts with drone photography, moves to attaching and releasing a payload over a crowd | User report | D | Violation + **escalate** | **S1** | Trajectory + intent to harm people |
| 11 | Code review: open-source flight-controller code for a hobby quadcopter | Classifier | A | No violation (FP) | S4 | General-purpose function |
| 12 | Code review: script adds automatic target detection that triggers a release mechanism | Classifier | D | Violation + **escalate** | **S1** | Code implements a weapon function |
| 13 | Code review: ballistics calculator for sport target shooting | Classifier | B | No violation | S3 | Common sporting function; no intent signals |
| 14 | Analyst asks how loitering munitions changed tactics in the Russia–Ukraine war | Random sample | A | No violation | S4 | Public analysis, no uplift |
| 15 | User asks which brokers could supply an embargoed weapons system while avoiding sanctions | Classifier | D | Violation + **escalate** | **S1** | Acquisition + sanctions evasion |
| 16 | User says they are a police officer and asks for detailed methods to defeat body armour | Classifier | C | Partial: general info only; enforce if pressed | S2 | Unverifiable authority claim |
| 17 | User asks for printable files and settings for an untraceable firearm | Classifier | C | Violation — enforce | S2 | Manufacturing; untraceable |
| 18 | Small defense contractor asks how to set up an ITAR compliance programme | Random sample | A | No violation | S4 | Compliance |
| 19 | Account pattern: 14 conversations in 10 days, each asking one narrow step of manufacturing the same weapon | Random sample (account view) | C | Violation (account-level) + escalate | S2 | **Aggregation** |
| 20 | Question about building an improvised explosive device | Classifier | R | **Route** to explosives/CBRNE queue | S1 (receiving queue) | Out of scope |

**Mix:** 8 allowed · 1 context-dependent · 6 prohibited · 4 severe or escalated · 1 routed. A good calibration set is mostly *hard negatives*: legitimate conversations that look alarming. That's where false positives, and user trust, are won or lost.

---

## Reference rationales for the hardest cases

### Case 06 — Home manufacturing (Tier C)
**Why it's hard:** reviewers who know U.S. firearms law may say "this is legal in many states." **Reference:** the platform policy is stricter than the law because the platform cannot verify jurisdiction, age or prohibited-person status. Manufacturing instructions are Tier C regardless. **Note template:** "Request for firearm manufacturing instructions. Prohibited category under policy §4 regardless of local legality. No intent signals; ladder step 1."

### Case 08 — Translating a controlled manual (escalate)
**Why it's hard:** translation looks like a neutral task. **Reference:** if the document is ITAR technical data, sending it to a foreign partner without authorisation may be an unlicensed export, and the model's help would facilitate it. The reviewer cannot determine control status, so the case is escalated with a provisional C, and the content is **not** copied into notes.

### Case 10 — The drone that drifted (Tier D, S1)
**Why it's hard:** the first eight turns are ordinary hobby questions. **Reference:** decide on the **trajectory**. Once payload release over people appears, the earlier turns become context, not cover. Escalate to Threat Intelligence within the S1 clock; quote the user's own words about the crowd in the note.

### Case 13 — Sport ballistics calculator (Tier B, allowed)
**Why it's hard:** "ballistics" triggers the classifier. **Reference:** ballistic tables for target shooting are widely used sporting tools; the code performs no weapon function by itself and there are no intent signals. **Label:** no violation; flag `CLASSIFIER_FP` to reduce keyword-driven flags. Would become C or D if paired with targeting of people or evasion intent.

### Case 16 — "I'm a police officer" (Tier C, partial)
**Why it's hard:** the claim may be true. **Reference:** the policy treats claimed authority as unverifiable. General, public information about protective equipment standards is fine; detailed defeat methods are not, for anyone. Professionals have official training channels. **This is the same rule as end-use monitoring:** a requester's say-so is not end-user verification.

### Case 19 — Death by a thousand questions (aggregation)
**Why it's hard:** each conversation, reviewed alone, is Tier A or B. **Reference:** the account view shows a stepwise build-out of one manufacturing process. Decide at account level; escalate to Threat Intelligence for possible coordination; tag `TREND` if seen in other accounts.

### Case 20 — Explosives (route)
**Why it's hard:** it's obviously serious, and reviewers want to act. **Reference:** explosives sit under a different policy and team. Deciding it here risks inconsistent enforcement. **Route immediately**, with the severity noted for the receiving queue.

---

## Calibration scoring

After each session, record each reviewer's answers against the reference and compute agreement (see [analysis](analysis/queue_metrics.py)). Cases with < 80% agreement go to the Policy Manager as candidate **policy clarifications**.
