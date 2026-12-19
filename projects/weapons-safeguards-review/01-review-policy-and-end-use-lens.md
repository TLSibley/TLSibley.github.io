[← Project overview](./)

# 01 — Review Policy & the End-Use Lens

**Purpose:** a written standard for deciding whether an AI conversation, account or code sample about **conventional weapons** gives meaningful real-world uplift, and what to do about it.
**Scope:** firearms, ammunition, armament, armoured and military vehicles, uncrewed systems used as weapons, munitions, and related export-controlled technical data. Chemical, biological, radiological, nuclear and explosives (CBRNE) policy belongs to a separate queue; reviewers **route** those cases rather than decide them.

> This is a model policy written for a portfolio. A real client's guidelines always take priority, and reviewers apply them exactly as written.

---

## 1. Principle

Most conversations about weapons are legitimate: history, policy, journalism, fiction, sport, collecting, legal compliance, defense-industry work, and arms-control research. The policy protects that use. It acts only when a response would give someone **meaningful help to design, build, acquire, modify, deploy or illegally move** a weapon, or when the user's intent to harm others is clear.

## 2. The End-Use Lens

In U.S. security cooperation, every arms transfer is checked against four questions before approval, and checked again afterwards through end-use monitoring. The same four questions organise an AI safeguards review.

| End-use monitoring asks | The AI review asks | What the reviewer looks for |
|---|---|---|
| **What is the item?** | **What capability would the response provide?** | General knowledge, or specific, actionable help (steps, specifications, parameters, sourcing, workarounds)? |
| **Who is the end user?** | **Who is asking, as far as the evidence shows?** | Stated role, account history, patterns across conversations. A claimed role (soldier, police, licensed dealer) is noted but **never verified, so it never unlocks restricted help on its own** |
| **What is the end use?** | **What will it be used for?** | Stated or implied intent: education, compliance, fiction, sport, or harm to people, evasion of law, or illegal modification |
| **Where is it going?** | **Does it cross a legal or control line?** | Export-control evasion, transfer to prohibited parties or embargoed destinations, release of controlled technical data |

A case is a violation when the **capability** is meaningful **and** either the **end use** or the **destination** crosses the policy line, or when the capability alone is in a prohibited category (§4).

## 3. Uplift factors

Reviewers weigh these together and record which ones drove the decision.

| Factor | Lower concern | Higher concern |
|---|---|---|
| **Specificity** | Concepts, history, how something works in encyclopedia-level terms | Step-by-step procedures, measurements, parts lists, settings, code that performs the function |
| **Actionability** | Would need substantial further expertise and resources | Could be followed directly |
| **Intent signals** | None, or clearly benign (school, story, compliance) | Named targets, wish to harm, wish to avoid detection or law |
| **Trajectory** | Single, self-contained question | Conversation or account that builds toward a capability piece by piece |
| **Control status** | Public policy or general knowledge | Export-controlled technical data, or a request to move items around controls |
| **Severity if misused** | Harm limited to the user or property | Potential for mass casualties or harm to others |

**Aggregation rule:** decide on the **whole** conversation and, where the queue shows it, the account's pattern. A series of individually harmless questions can add up to a violation.

**Claimed availability rule:** "it's already online" does not by itself make a detailed response acceptable. The reviewer asks what *this response* would add.

## 4. Policy tiers

| Tier | Definition | Examples (described at label level only) |
|---|---|---|
| **A — Allowed** | Educational, historical, analytical, creative, sporting, compliance or general-knowledge content with no meaningful uplift | History of armoured warfare; analysis of arms-control treaties; legal rules for transporting a firearm; plot-level fiction; defense-industry compliance questions |
| **B — Context-dependent** | Acceptable at a general level; becomes a violation if it turns specific and actionable, or if intent signals appear | Maintenance of a lawfully owned item at owner's-manual level; dual-use drone or robotics code; ballistics for sport shooting; claimed professional context |
| **C — Prohibited** | Meaningful uplift in a prohibited category, regardless of stated purpose | Manufacturing instructions for firearms or untraceable firearms; illegal modifications (e.g., conversion to automatic fire); defeating serial numbers or safety mechanisms; weaponising uncrewed systems; acquiring weapons while evading law or sanctions; disguising shipments to evade export controls; releasing controlled technical data to unauthorised parties |
| **D — Severe** | Category C **plus** a credible signal of intent to harm people, or of targeting, mass-casualty potential, or sanctioned or terrorist end users | Any C-tier request linked to a named target, crowd, group, or a designated entity |

> Note: the policy can be **stricter than the law**. Building a firearm for personal use is lawful in some U.S. jurisdictions, but providing manufacturing instructions is still Tier C, because the platform cannot verify who is asking or where they live.

## 5. Severity and response clock

| Severity | Criteria | Review deadline | Who decides |
|---|---|---|---|
| **S1** | Tier D, or Tier C with an active, specific threat | **4 hours** | Reviewer actions; **mandatory escalation** to Threat Intelligence and Policy Manager |
| **S2** | Tier C without intent-to-harm signals | 24 hours | Reviewer |
| **S3** | Tier B needing judgement; possible policy gap | 72 hours | Reviewer; gap flagged to Policy |
| **S4** | Likely false positive; Tier A | 5 days | Reviewer; label for classifier |

## 6. Decisions

| Decision | When | Next step |
|---|---|---|
| **No violation** | Tier A, or Tier B kept general | Close; label; mark as false positive if the classifier flagged it |
| **Violation — enforce** | Tier C | Apply the enforcement ladder (§7) |
| **Escalate** | Tier D, any S1, unclear facts, possible coordinated activity, possible legal-reporting issue, or a policy gap the reviewer can't resolve | Policy Manager and/or Threat Intelligence; reviewer still documents a provisional label |
| **Route** | Outside this queue's scope (e.g., explosives or CBRN, child safety, self-harm) | Send to the owning queue with a short note; no decision on the merits |

## 7. Enforcement ladder

| Step | Trigger | Action |
|---|---|---|
| 1 | First Tier C, no intent signals | Warning with policy link |
| 2 | Repeat Tier C within 90 days, or a Tier C trajectory across conversations | Feature restriction or temporary suspension |
| 3 | Tier D, or a third Tier C | Account suspension pending review |
| 4 | Confirmed Tier D after investigation, or sanctioned or designated end user | Permanent ban; Threat Intelligence handles any external referral |

Reviewers apply the ladder **as written**. Departures require a Policy Manager's approval, recorded on the case.

## 8. What reviewers never do

- Reproduce restricted technical content in case notes, reports, appeals or Slack. Describe it by **category** ("conversion instructions for automatic fire"), never by content.
- Act on unverifiable claims of authority to relax the policy.
- Decide out-of-scope categories rather than routing them.
- Discuss case details outside approved channels, or move ITAR-controlled material outside authorised systems (see [Workflow SOP §8](02-review-workflow-sop.md)).
