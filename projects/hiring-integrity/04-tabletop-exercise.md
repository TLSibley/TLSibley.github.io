[← Engagement overview](./) · [Portfolio](../../index.html#portfolio)

# 04 — Executive Tabletop Exercise & After-Action Report

**Exercise name:** SECOND FACE
**Client:** Ashby Ridge Technologies *(fictional)* · **Conducted:** 20 November 2026, 90 minutes, in person
**Facilitator:** Sibley Governance Group · **Format:** discussion-based, no-fault, six timed injects

---

## Part 1 — Exercise Plan

### Objectives
1. Test whether leaders know **who decides** at each point when a current employee may not be who they claim to be.
2. Exercise **HR–Security–Legal coordination** under time pressure, including the 72-hour DoD reporting clock.
3. Surface the **discrimination risk** in a fraud response, and practise avoiding it.
4. Test **third-party** handling (staffing agency) and **AI tool** accountability.

### Participants
COO (executive sponsor), CHRO, CISO, General Counsel, Director of Talent Acquisition, Director of Contracts & Compliance, IT Operations Manager, Communications lead. Observer: prime contractor's supplier-security liaison (by invitation).

### Ground rules
No-fault. Decide with the information on the card. "We'd look it up" is fine — say what you'd look up and who owns it.

### Scenario (different from the real case on purpose)
Ashby Ridge has placed a contract software developer, **"Contractor J,"** through a staffing agency on a prime's program. J was interviewed by the agency using its own AI video-interview tool, then once by Ashby Ridge by video. J has worked for five weeks with excellent output.

### Injects

| # | Time | Inject | Key questions |
|---|---|---|---|
| 1 | 0:00 | A teammate messages HR: *"On today's call J's face froze but the voice kept going. Third time."* | Who receives this? Is it HR's issue or Security's? What can you check without accusing anyone? |
| 2 | 0:15 | SOC reports J's laptop has a USB device identifying as a KVM adapter and logins via a residential VPN in Ohio. J's file says Georgia. | Do you disable access now or watch? Who has authority? What evidence do you preserve? |
| 3 | 0:30 | The agency says J passed *its* identity check and asks Ashby Ridge not to contact J directly. | Whose identity standard applies? What does the contract say? Who calls the agency? |
| 4 | 0:45 | Forensics: J's account accessed a folder of CUI-marked design documents yesterday. | Does the DFARS 72-hour reporting clock start? Who decides, and when does the clock start? Who notifies the prime? |
| 5 | 1:00 | A senior manager proposes: *"From now on, extra screening for anyone with a foreign degree or a heavy accent."* | Is this lawful? Would it work? What do you do instead? |
| 6 | 1:10 | A trade reporter emails Communications: *"We hear a North Korean worker was inside an Ashby Ridge defense program."* | What do you say? Who approves it? What can't you say? |

---

## Part 2 — After-Action Report

### What went well
- **The CISO acted decisively at Inject 2**, proposing to isolate the device while preserving it, and asked Legal to confirm before disabling the account.
- **General Counsel correctly identified at Inject 4** that the 72-hour DFARS clock likely starts when the company discovers that the incident affected covered defense information, and asked for that determination to be logged with a timestamp.
- **The CHRO rejected Inject 5 immediately** and explained why: it targets national origin, catches few frauds, and would expose the company to discrimination claims. *(The fairness analysis in this repository was presented right after the exercise to support the point.)*

### Gaps observed

| # | Observation | Impact | Recommendation | Control |
|---|---|---|---|---|
| AAR-1 | Participants disagreed for 11 minutes over whether Inject 1 belonged to HR or Security | Delay; evidence could be lost | Create a single **Hiring Integrity intake** with a joint HR–Security triage owner | HI-11 |
| AAR-2 | No one knew whether Ashby Ridge could verify an agency contractor's identity itself | Fraud via third parties stays invisible | Agency contracts must require identity proofing to Ashby Ridge's standard, with audit and re-verification rights | HI-12 |
| AAR-3 | Authority to suspend a worker's access pending investigation was unclear when HR and Security disagreed | Paralysis or overreaction | Define **suspend-access authority** (CISO) separate from **employment action authority** (CHRO + Legal) | HI-13 |
| AAR-4 | The agency's AI video-interview tool was unknown to Ashby Ridge — no inventory, no terms | Unmanaged AI influencing who works on CUI programs | Extend AI tool inventory and vendor terms to **third parties' AI tools** used for Ashby Ridge placements | HI-14 |
| AAR-5 | Communications had no pre-approved holding statement and nearly confirmed an unverified attribution | Legal and reputational exposure; could compromise law enforcement | Holding statement library; Legal approves any attribution | Roadmap item R-16 |
| AAR-6 | The group initially wanted to confront J by video call before preserving evidence | Tips off the actor; evidence destroyed | Playbook: preserve → contain → verify → act | HI-13 |

### Participant feedback (anonymous, 8 of 8 responded)
- 8/8 said the exercise exposed at least one decision they did not know who owned.
- 7/8 asked for a repeat in 12 months with the prime contractor participating.

### Follow-up actions

| Action | Owner | Due |
|---|---|---|
| Draft Hiring Integrity intake charter (AAR-1, AAR-3) | CHRO + CISO | 15 Jan 2027 |
| Agency contract amendment (AAR-2, AAR-4) | Contracts | 28 Feb 2027 |
| Suspected Fraudulent Worker playbook (AAR-6) | CISO + Legal | 31 Jan 2027 |
| Holding statement library (AAR-5) | Communications + Legal | 31 Dec 2026 |
| Repeat exercise with prime | COO | Nov 2027 |
