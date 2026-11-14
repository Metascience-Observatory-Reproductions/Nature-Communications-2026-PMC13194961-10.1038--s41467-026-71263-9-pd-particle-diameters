"""Regenerate the 'Particle Diameter (nm)' values of sheet 'Fig. 1c' (Source Data of
Nature Communications 17:4550) from a seeded NumPy generator, and compare cell by cell.

Recipe:  np.random.seed(1); d = np.random.normal(12, 5.5, 32); d = d[d > 0]
The 31 positive draws equal the values in sheet rows 22-52 (cells B22:B52), in order.
Draw number 5 (zero-based) is negative and appears nowhere in the column.
Sheet rows 3-21 (B3:B21) are NOT reproduced (see README, "Not explained").

Writes compare.csv; exits non-zero unless every one of the 31 cells equals the
generated value rounded to the three printed decimals.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
PUBLISHED = HERE / "Nature-Communications-2026-PMC13194961-10.1038--s41467-026-71263-9-pd-particle-diameters.csv"

rs = np.random.RandomState(1)
draws = 12 + 5.5 * rs.standard_normal(32)        # == np.random.normal(12, 5.5, 32) after seed(1)

# rows of the published column, in order
pub = {int(r["Sheet row"]): float(r["Particle Diameter (nm)"]) for r in csv.DictReader(open(PUBLISHED, encoding="utf-8"))}

# the positive draws fill sheet rows 22..52 in order; the negative draw is skipped
keep = [i for i, g in enumerate(draws) if g > 0]
dropped = [i for i, g in enumerate(draws) if g <= 0]
assert len(keep) == 31
rows = list(range(22, 53))

TOL = 0.0005 + 1e-9                              # half the printed step (3 decimals)
out, bad = [], 0
for row, pos in zip(rows, keep):
    g = float(draws[pos])
    p = pub[row]
    ok = abs(p - g) <= TOL
    bad += not ok
    out.append({"sheet_row": row, "cell": f"B{row}", "stream_position": pos,
                "published": repr(p), "generated": repr(g),
                "diff": "0" if p == g else f"{p - g:.2e}"})

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

skipped = ", ".join(f"draw {i} = {draws[i]:.3f}" for i in dropped)
print(f"seed 1, normal(12, 5.5): not positive and skipped: {skipped}")
print(f"B22:B26  <- draws 0-4   : {sum(abs(pub[r]-draws[i])<=TOL for r, i in zip(rows[:5], keep[:5]))} of 5 reproduced")
print(f"B27:B52  <- draws 6-31  : {sum(abs(pub[r]-draws[i])<=TOL for r, i in zip(rows[5:], keep[5:]))} of 26 reproduced")
print(f"\n{len(out) - bad} of {len(out)} claimed values reproduced (B3:B21, 19 values, not claimed).")
sys.exit(0 if bad == 0 else 1)
