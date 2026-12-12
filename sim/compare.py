"""Paired comparisons from sim/results.csv (synthetic-data simulation).

Every policy ran on the same 200 made-up worlds per scenario, so we compare
them run by run. Prints the numbers quoted in Section V-G of the report and
writes them to sim/compare.md.

Run:  python3 sim/compare.py
"""
import csv
import math
import os
import statistics as st

HERE = os.path.dirname(os.path.abspath(__file__))
REVIEW_SECONDS = 15   # Table III, estimate


def load():
    rows = list(csv.DictReader(open(os.path.join(HERE, "results.csv"))))
    d = {(r["scenario"], int(r["run"]), r["policy"]): r for r in rows}
    scen = list(dict.fromkeys(r["scenario"] for r in rows))
    runs = sorted(set(int(r["run"]) for r in rows))
    return d, scen, runs


def num(x):
    return None if x in ("", "nan") else float(x)


METRICS = {
    "found (points)": lambda r: 100.0 * (r["found"] == "True"),
    "found within 60 min (points)": lambda r: 100.0 * (r["found60"] == "True"),
    "map mass within 500 m": lambda r: num(r["near_mass"]),
    "sightings lost to overwriting": lambda r: float(r["lost"]),
    "false leads sent": lambda r: float(r["false_leads"]),
}
PAIRS = [("P4", "P0"), ("P4", "P1"), ("P4", "P2"), ("P4", "P3"), ("P4", "P5")]


def paired(d, s, runs, a, b, f):
    xs = []
    for i in runs:
        x, y = f(d[(s, i, a)]), f(d[(s, i, b)])
        if x is not None and y is not None:
            xs.append(x - y)
    if len(xs) < 2:
        return float("nan"), float("nan")
    m = st.mean(xs)
    e = 1.96 * st.stdev(xs) / math.sqrt(len(xs))
    return m, e


def main():
    d, scen, runs = load()
    out = ["# Paired comparisons (synthetic-data simulation)", "",
           "Difference = first policy minus second, on the same worlds. "
           "The number after the plus-minus sign is a 95% interval half-width. "
           "If the interval includes zero, the simulation does not show a difference.", ""]
    for s in scen:
        out += [f"## {s}", "", "| Metric | " + " | ".join(f"{a} minus {b}" for a, b in PAIRS) + " |",
                "|---" * (len(PAIRS) + 1) + "|"]
        for name, f in METRICS.items():
            cells = []
            for a, b in PAIRS:
                m, e = paired(d, s, runs, a, b, f)
                dec = 3 if "mass" in name else 1 if "points" in name else 2
                cells.append("n/a" if math.isnan(m) else f"{m:+.{dec}f} ± {e:.{dec}f}")
            out.append(f"| {name} | " + " | ".join(cells) + " |")
        out.append("")
        out.append("Reviewer minutes per true lead found (all reviews done before the lead or the end, "
                   f"divided by leads found, at {REVIEW_SECONDS} s per review):")
        out.append("")
        for p in ["P0", "P1", "P2", "P3", "P4", "P5"]:
            rv = sum(float(d[(s, i, p)]["reviews"]) for i in runs)
            fd = sum(d[(s, i, p)]["found"] == "True" for i in runs)
            out.append(f"- {p}: {rv * REVIEW_SECONDS / 60 / max(fd, 1):.0f} min")
        sv = [int(d[(s, i, 'P4')]["sightings"]) for i in runs]
        out += ["", f"Runs where the child passed a camera that would flag her at all: "
                f"{100.0 * sum(x > 0 for x in sv) / len(sv):.0f}%", ""]
    text = "\n".join(out) + "\n"
    open(os.path.join(HERE, "compare.md"), "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
