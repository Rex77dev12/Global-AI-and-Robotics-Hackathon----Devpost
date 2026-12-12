# Testing guide for the teammate

This is what to check before the report is submitted. Each step has what you do and, right next to it, what you should see and what it means if you see something else.

Everything here runs on a normal laptop. You need Python 3 with NumPy for the simulation, and LaTeX or an Overleaf account to rebuild the PDF. Open a terminal in the top folder of this repository before you start.

Plain words used below:
- The simulation is our own small program that invents a city, cameras and a child's path, then tries six search strategies on it. Its numbers are about that made-up city, not any real one.
- A "run" is one made-up city with one made-up child path. Every strategy is tried on the same runs, so they get the same luck.
- P0 to P5 are the six strategies. P4 is our full design. The report's Section IV-B explains each one.

## 1. Check the Section V calculations

1. Do: type `python3 calc/section5_numbers.py` and press Enter.
   - Good result: it prints in under a second, ending with two lines about the order of footage requests: "order ('X', 'Y'): expected detectable mass kept = 0.10" and "order ('Y', 'X'): expected detectable mass kept = 0.16".
   - Bad result: an error, or numbers that differ from Section V-A to V-F of the PDF. Tell T which number, because the report and the script must agree.
2. Do: pick any three numbers it prints and find them in Section V of the PDF.
   - Good result: each one appears in the PDF with the same value (rounded the same way).
   - Bad result: a number in the PDF that the script does not print, or prints differently. Note the section and the number.

## 2. Quick check that the simulation runs

3. Do: type `python3 sim/lantern_sim.py --quick` and press Enter.
   - Good result: it finishes in under a minute and prints a table for "base" with six rows, P0 to P5. P4's row starts with "75 ± 32" found within 150 minutes, and P1's row starts with "50 ± 37". It also writes two new files, sim/quick_results.md and sim/quick_results.csv (they are ignored by git, so they won't be committed).
   - Bad result: "No module named numpy" means NumPy is missing; install it with `python3 -m pip install numpy` and try again. Slightly different numbers can happen on a much older or newer NumPy; that is fine as long as it runs. Any other error, copy the last ten lines to T.

## 3. Full simulation (the numbers in the report)

4. Do: type `python3 sim/lantern_sim.py` and press Enter, then wait.
   - Good result: about 8 minutes on a 4-core machine (longer on fewer cores). It prints six tables (base, night, offline30, clocks_bad, short_retention, one_reviewer) and overwrites sim/results.md and sim/results.csv.
   - Bad result: it stops with an error, or takes over 40 minutes. Tell T. You can still use the committed results files, which are the ones the report quotes.
5. Do: type `git diff --stat sim/` after it finishes.
   - Good result: no change, or only the "Run time" line in sim/results.md changed. That means you reproduced our numbers exactly.
   - Bad result: many numbers changed. This can happen with a different NumPy version. Don't commit the new files; tell T your NumPy version (`python3 -c "import numpy; print(numpy.__version__)"`).
6. Do: type `python3 sim/compare.py` and press Enter.
   - Good result: it prints run-by-run differences for each case and rewrites sim/compare.md. In "base", the P4 minus P1 found difference is +22.5 ± 6.3, and in "one_reviewer" the P4 minus P0 found difference is +36.5 ± 6.7.
   - Bad result: different values here after step 5 showed no change means something is wrong. Tell T.

## 4. Check the report against the simulation

7. Do: open sim/results.md, go to "base", and compare it with Table IV in the PDF (Section V-G).
   - Good result: found rates (62, 43, 66, 64, 66, 66 percent), found within 60 minutes, and false leads match.
   - Bad result: any mismatch. Note the policy and the column.
8. Do: open sim/compare.md and check every number with a "±" in Section V-G of the PDF.
   - Good result: each one appears in compare.md (for example +4.0 ± 4.4 in base, P4 minus P0; 0.47 ± 0.12 sightings saved in short_retention, which compare.md shows as -0.47 ± 0.12 for P4 minus P0).
   - Bad result: a "±" number in the report you can't find. Tell T which one.
9. Do: read Section V-G's paragraph "What it does not support".
   - Good result: it says the simulation did not show that negative evidence or the missing-footage rule matter. That is intended. Judges reward honest results, and the rules forbid made-up ones.
   - Bad result: if anyone edits the report to claim these two things were shown, that would be false. Don't let that in.

## 5. Try the simulation yourself (optional, good for the final round)

10. Do: open sim/lantern_sim.py, find `review_per_min=16.0` near the top (about line 56), change it to `review_per_min=4.0`, save, and run step 3 again.
    - Good result: it runs. The map-based strategies (P2 to P5) should lose less than P0 and P1 when reviewers are scarcer. This is the main argument of the report, and seeing it yourself helps you answer questions about it.
    - Bad result: none expected. Change the line back to 16.0 afterwards and don't commit the edit.
11. Do: change `n_cam=500` (about line 53) to `n_cam=250`, run step 3, then change it back.
    - Good result: every strategy finds the child less often, because she passes fewer cameras.
    - Bad result: none expected. Change it back afterwards.

## 6. Check the PDF before submitting

12. Do: run `./build.sh` (or upload report/main.tex and report/references.bib to Overleaf and compile with pdfLaTeX and BibTeX).
    - Good result: LANTERN_report.pdf is rebuilt, 9 pages, with no "??" anywhere (a "??" means a broken reference).
    - Bad result: an error about a missing package means LaTeX is incomplete; use Overleaf instead.
13. Do: search the PDF for red text.
    - Good result: none left, after the team fills Team ID, team name, member names, department and email, and confirms the AI-use sentence at the end of Section VI.
    - Bad result: any red text left. It must be filled before submitting, because the rules require team details on the first page.
14. Do: check the section order on the PDF: Title, authors, Abstract, Index Terms, I Introduction, II Related Work, III Proposed Methodology, IV Experimental Setup, V Results and Discussion, VI Conclusion, References.
    - Good result: exactly that order, which the rules require.
    - Bad result: anything missing or moved. Tell T.
15. Do: open three references at random from the list and look them up online.
    - Good result: each one exists with the same title, authors and year.
    - Bad result: one you can't find. Tell T which number.
