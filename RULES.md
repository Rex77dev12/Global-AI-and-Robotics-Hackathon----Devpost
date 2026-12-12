# Rules sheet: Global AI & Robotics Hackathon 2026

Summary of the rule book as pasted by the team on 12 December 2026. The official rule book and
the event's Discord/WhatsApp channel are the source of truth; check them for changes.

## Deadlines (with time zone)

| Round | Platform | Deadline | Late allowed? |
|---|---|---|---|
| Report | Official submission form (Team Leader, once) | Before 10:00 AM PKT (UTC+5), 13 Dec 2026 = 10:30 AM IST | No |
| Final round (top teams) | Google Meet or Zoom | Announced by organisers | Skipping it as a finalist = disqualification |

## Required deliverables

- [ ] One PDF, in English, IEEE paper style
- [ ] Headings in this order: Title; Author Names and Affiliations; Abstract; Index Terms;
      I. Introduction; II. Literature Review / Related Work; III. Proposed Methodology;
      IV. Experimental Setup; V. Results and Discussion; VI. Conclusion; References.
      **Status: all present, in this order.**
- [ ] Team ID, team name and member names on the first page. **Status: red placeholders, team to fill.**
- [ ] If a link is submitted instead of a file, keep it open until results are announced.
- Code, models and demo videos are **not** needed and **not** scored.

## Constraints and how the report handles them

| Rule | How LANTERN's report meets it |
|---|---|
| Original work, written by the team | Team must read, edit and own it (see README step 2). |
| Cite all sources | 27 references, each checked online; every borrowed idea is cited where used. |
| Honest numbers: from own calculation, a cited source, or marked as estimate | Table III marks each input as cited or "E"; Section V shows every calculation; `calc/section5_numbers.py` reproduces them. Section V-G is our own simulation on synthetic data, labelled as such and reproducible from `sim/`. No real-world measurements are claimed. |
| AI tools allowed as helpers, must be disclosed, every member must be able to explain | Disclosure paragraph at the end of Section VI (team to confirm the last sentence). |
| Fresh work, started after the event began | Written on 12 Dec 2026 after the problem statements were released. |
| Only registered members write it | Mentors may guide, not write. |
| Problem cannot be changed once confirmed | Report is for Domain 1, "Last Seen". If the team confirmed Domain 2, this report does not fit. |

## Judging (report only, out of 100)

| Criterion | Marks | Evidence in the report |
|---|---|---|
| Innovation and creativity | 25 | Search-theory framing, negative evidence, clock estimation, expiry-aware planner, federated edge |
| Technical soundness | 25 | Equations, failure table, test plan with baselines and ablations, hypotheses H1-H6 |
| Impact and relevance | 20 | Direct answer to "where to look next"; misuse safeguards |
| Feasibility and scalability | 15 | Owner tiers, edge processing, bandwidth and review-load calculations |
| Report quality | 15 | Structure, assumption register, references |

Tie-break: higher Technical soundness, then judges' vote.

## Final round

5-minute presentation plus 3 to 5 minutes of questions, at least two members on camera. Any member
can be asked about any part. Prep: [FINAL_ROUND.md](FINAL_ROUND.md).
