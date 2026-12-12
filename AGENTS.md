# Notes for coding agents working on LANTERN

- Everything for this project lives in this repository. The same files are also kept in the
  `global-ai-robotics-2026-lantern/` folder of the Hackathons repo; keep the two in step if both are edited.
- The deliverable is the IEEE-style PDF report. Edit `report/main.tex` and `report/references.bib`,
  then run `./build.sh`, which rebuilds `LANTERN_report.pdf`.
- The rule book requires these headings in this order: Title; Author Names and Affiliations;
  Abstract; Index Terms; I. Introduction; II. Literature Review / Related Work; III. Proposed
  Methodology; IV. Experimental Setup; V. Results and Discussion; VI. Conclusion; References.
  Do not add, rename or reorder top-level sections.
- Every number must come from a calculation shown in the report, a cited source, or be marked as
  an estimate ("E" in Table III). If you change an input, change `calc/section5_numbers.py`, rerun
  it, and update Section V to match. Never add a real-world measured result: none exists.
- Every reference must be real and checked online before it is added. If a detail (pages, issue)
  cannot be confirmed, leave it out.
- Red `\FILL{...}` placeholders are for the team (names, team ID, AI-use sentence). Never invent
  names or IDs.
- Keep the writing plain, with no unexplained jargon.

- The simulation in sim/ uses made-up data only. Any number quoted from it must say so, must match sim/results.md or sim/compare.md, and the results files must come from a full run with the committed seed. Never present simulation output as a real-world measurement.
