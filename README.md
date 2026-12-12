# LANTERN: report for the Global AI & Robotics Hackathon 2026

**LANTERN: an uncertainty-first search assistant for finding a missing child across a city's
camera network.** Domain 1 (AI/ML), problem "Last Seen".

This event scores **only the written report** (an IEEE-style PDF). There is no app or backend to
build. The repository also holds a small simulation on made-up data that backs Section V.
The file to submit is **[LANTERN_report.pdf](LANTERN_report.pdf)** (9 pages, IEEE two-column).

| | |
|---|---|
| Event | Global AI & Robotics Hackathon 2026, IEEE RAS Student Branch Chapter, COMSATS University Islamabad, Abbottabad Campus |
| Format | 24 hours online, 12 to 13 December 2026, report only |
| Deadline | Before **10:00 AM PKT, 13 December 2026** (10:30 AM IST). Team Leader submits once through the official form. No late entries. |
| Rules summary | [RULES.md](RULES.md) |
| Final round prep | [FINAL_ROUND.md](FINAL_ROUND.md) (5-minute talk + likely questions) |
| Testing guide | [TESTING.md](TESTING.md) (step-by-step checks for the teammate, each with its expected result) |

## What the team must do before submitting

1. **Fill the red placeholders** in `report/main.tex` (search for `\FILL{`), then rebuild:
   - Team ID and team name (first page, required by the rules)
   - Member names (mark the Team Leader), department, university, city, country, contact email
   - The AI-use sentence at the end of Section VI: keep it only if it is true, or edit it.
2. **Read the whole report and own it.** The rules say the team writes the report, AI may only
   help and must be disclosed, and judges may ask *any* member about *any* part in the final
   round. Change anything you disagree with or can't explain.
3. **Check the estimates** in Table III. Each one is marked "E". If you have better numbers for
   your city, change them in `calc/section5_numbers.py`, rerun it, and update Section V.
4. **Run the checks in [TESTING.md](TESTING.md).**
5. **Rebuild the PDF** (below) and open it to check no red text is left.
6. **Submit** the PDF through the official form before 10:00 AM PKT on 13 December. Aim for at
   least an hour early and save a screenshot of the confirmation.

## Rebuild the PDF

```sh
./build.sh          # needs pdflatex + bibtex with the IEEEtran class
```

On Debian/Ubuntu: `apt-get install texlive-latex-base texlive-latex-recommended texlive-latex-extra texlive-publishers texlive-fonts-recommended`.
No LaTeX installed? Upload `report/main.tex` and `report/references.bib` to Overleaf and compile
there (pdfLaTeX, BibTeX).

## What's in this repository

```
LANTERN_report.pdf          the report to submit (built from report/)
report/main.tex             LaTeX source, IEEEtran conference class; figures are drawn in TikZ inside it
report/references.bib       27 references, each checked online on 12 Dec 2026
calc/section5_numbers.py    recomputes the six calculations in Section V-A to V-F
sim/lantern_sim.py          the simulation on made-up data (Section IV-B, V-G); numpy only
sim/compare.py              run-by-run comparisons quoted in Section V-G
sim/results.md, .csv        simulation output the report quotes (200 runs per case, seed 2026)
sim/compare.md              comparison output the report quotes
TESTING.md                  checks for the teammate
build.sh                    rebuilds the PDF
RULES.md                    rules sheet and how the report meets each rule
FINAL_ROUND.md              5-minute talk outline and Q&A prep
```

## The idea in one paragraph

A "detect everyone and alert on the best match" pipeline drowns responders: under our stated
estimates, one match is right about 6 times in 10,000. LANTERN treats the case as a **search**
problem (as in classical search theory): it keeps a probability map of where the child could be
on the street network under several hypotheses (lost on foot, with an adult, in a vehicle),
updates it with matches **and** with footage that was checked and showed nothing, and never
treats unchecked footage as a negative. Camera clocks and the time of the first frame are
estimated, not trusted. Video stays with each camera owner; edge agents send only candidate
crops. A planner ranks which footage to request next by expected gain per minute and asks owners
to preserve footage before it is overwritten. People make every decision, and the tool is locked
to an authorised case so it can't be used to track anyone else.

## The simulation, in short

Everything in it is invented: a 6.4 km square city, 500 cameras, a child's path drawn from four
stories (lost, with an adult, in a car, indoors). Six search strategies run on the same 200
worlds per case. Results on that made-up city:

- Full LANTERN found the child in 66% of runs, against 43% for asking every owner in random order.
- With only one review per minute, it found her in 66% against 29% for nearest-cameras-first.
- Preservation requests cut sightings lost to overwritten footage from 0.58 to 0.11 per run.
- Not supported: negative evidence and the "missing footage is not a negative" rule made no
  measurable difference here. The report says so.

These are simulation results, not real-world measurements.

## How the report maps to the judging criteria

| Criterion (marks) | Where the report earns it |
|---|---|
| Innovation and creativity (25) | Search-theory framing with negative evidence; "unknown is not absent" rule; clock offsets as estimated unknowns; footage-expiry-aware planner; federated edge design (Sec. I, III) |
| Technical soundness (25) | Equations (1)-(6), failure-mode table, a simulation run on synthetic data with 6 policies across 6 cases, plus planned component tests, stress tests, falsifiable hypotheses H1-H6 (Sec. III-V) |
| Impact and relevance (20) | Directly answers "find the child and decide where to look next"; misuse safeguards incl. custody check (Sec. III-I) |
| Feasibility and scalability (15) | Owner tiers, edge processing, bandwidth calculation, legal authorisation (Sec. III, V-D) |
| Report quality (15) | Required headings in order, assumption register, every number cited or marked E, 27 checked references |

## References check

Every reference was looked up online on 12 December 2026 (publisher, DOI, arXiv, CVF open
access, NIST, OJP, EU AI Act service desk, or the author's institution). Page numbers that could
not be confirmed were left out rather than guessed. No result in the report is a real-world measurement; Sections
IV-V say so and give calculations, a labelled simulation on synthetic data, and testable expectations.

## AI tools disclosure

Claude (Anthropic) was used as a helper: drafting and structuring text, the Section V
calculations, writing the simulation code, finding and checking references, LaTeX typesetting and figures. The rules allow AI
as a helper only when disclosed, with every member able to explain the report; the team is
responsible for reviewing and editing it before submission.
