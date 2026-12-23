---
title: "AI Adoption Plan: Client Intake Agent"
---

[← Back to portfolio](../index.html#portfolio)

# AI Adoption Plan: A Governed Client Intake Agent for Sibley Governance Group

**Status:** Completed, December 2026 ([verify certificate](https://www.credential.net/633e87ed-fffd-4584-a87e-1aecac490a66))
**Program:** MIT Professional Education, Applied Agentic AI for Organizational Transformation, Capstone Assignment 8.1
**Role:** Author, writing as principal of Sibley Governance Group
**Frameworks used:** NIST Cybersecurity Framework, NIST AI RMF and Generative AI Profile (AI 600-1), GDPR, CCPA, HIPAA applicability, ADKAR change model

📄 **[Read the full 5-page plan (PDF)](../documents/Sibley-AI-Adoption-Plan-Client-Intake.pdf)**

> *Planning document.* Sibley Governance Group is my AI governance consultancy. The plan describes a proposed pilot; all costs, volumes and targets are planning estimates, not measured results.

---

## 1. The problem
In an AI governance engagement, consultants receive client documents, sort them against an evidence checklist, chase missing items and draft a briefing before any real analysis begins. This preparation is expected to be the most repetitive part of the work, and it touches confidential client information, so speeding it up can't come at the cost of accuracy or client separation.

## 2. My approach
I recommended a bounded pilot of a **Client Intake and Evidence Coordinator**, an AI agent that organizes authorized documents, flags missing evidence and drafts source-linked briefings. Consultants approve every conclusion and client communication; the agent can't certify compliance or make legal decisions.

- **Technology choice.** An LLM (GPT-5.4 mini) with retrieval-augmented generation over approved sources, a single agent with narrow tools embedded in the intake workflow, and MCP connectors or custom APIs with permissions enforced outside the model. I compared rules-only and self-hosted open-weight alternatives and deferred them.
- **Cost model.** Capital, one-time, operating and staffing costs, with a break-even analysis instead of an assumed saving.
- **Security plan.** Controls mapped to Identify, Protect, Detect, Respond and Recover, including tests for cross-client access and malicious instructions hidden in documents.
- **Governance and ethics.** Conditional GDPR, CCPA and HIPAA applicability, NIST AI RMF structure, a speed-versus-oversight decision, and checks for bias across document types and language.
- **Adoption.** ADKAR-based training where completion means handling synthetic failure cases correctly, not just attending.
- **Crawl, walk, run.** Synthetic cases first, then up to five consenting engagements, then small cohorts, each stage behind evidence gates.

## 3. What I produced
- [AI Adoption Plan (PDF)](../documents/Sibley-AI-Adoption-Plan-Client-Intake.pdf): executive summary, context and information gaps, technology choice, cost model, security plan, governance and compliance, change management, scaling strategy and five KPIs with decision rules.

## 4. Result / impact
- **$5,200 pilot ceiling**, with year-one cost of about $27,760 at 100 intakes per month (planning estimates).
- **Break-even analysis:** savings reach the 15% target at roughly 131 intakes per month, and the plan says to keep the manual process if real volume doesn't support it.
- **Five KPIs** covering preparation time, evidence accuracy (≥95%), cost per intake, timely escalation (100%) and client isolation failures (0%).
- **Hard stop rules:** any confidentiality failure suspends the pilot, and speed or savings can't offset quality or confidentiality failures.

## 5. Instructor feedback
*Summarized in my own words.* My instructor described the plan as an outstanding example of disciplined, evidence-based AI adoption for an emerging consultancy. The feedback highlighted three strengths:

- **Economic rigor.** The cost analysis tests transaction volume, review effort and operating costs, treating AI as something that must justify its cost rather than assuming it saves money.
- **Governance design.** The plan separates restrictions on model training from data retention, enforces client isolation outside the model, and sets measurable conditions for expansion.
- **Knowing when not to scale.** Keeping the manual process when the evidence doesn't support automation was recognized as a mark of strategic maturity.

## 6. What this shows about me
This plan brings together everything an AI governance leader has to weigh at once: business value, cost, security, regulation, people and measurement. It reflects how I work: make the business case honestly, build the controls before the scale, and keep accountable humans in charge of every decision that matters.

---
*Last updated: December 22, 2026*
