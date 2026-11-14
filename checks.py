"""Consistency checks on the 'Fig. 1c' Source Data sheet; no random-number generator is needed
except check 7, which searches the seed-1 stream for the rows that were not reproduced."""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(next(HERE.glob("Nature-Communications-2026-*.csv")), encoding="utf-8")))
d = np.array([float(r["Particle Diameter (nm)"]) for r in rows])
sheet_row = np.array([int(r["Sheet row"]) for r in rows])
first, last = d[:19], d[19:]        # rows 3-21 (not reproduced), rows 22-52 (reproduced)

print("1. Summary the paper reports vs the 50 values in B3:B52")
print(f"   n = {len(d)}   mean = {d.mean():.4f} (text: 'The average diameter of Pd NPs is 11.6 nm.'; Fig. 1c label: D = 11.60 +- 5.48 (nm), n = 50)")
print(f"   SD with n-1 = {d.std(ddof=1):.4f}   SD with n = {d.std(ddof=0):.4f}  -> the label's 5.48 is the n-denominator SD")

print("2. Which rows the paper's mean needs")
print(f"   rows 3-21 (19 values, not reproduced): mean {first.mean():.3f}, SD(n) {first.std():.3f}")
print(f"   rows 22-52 (31 values, reproduced)   : mean {last.mean():.3f}, SD(n) {last.std():.3f}")
print(f"   the 31 reproduced values alone give {last.mean():.1f} nm and n = 31, not 11.6 nm and n = 50")

print("3. Histogram next to the data (columns 'Bin Center', 'Number of particles')")
centres = [float(r["Bin Center"]) for r in rows if r["Bin Center"] != ""]
counts = [int(r["Number of particles"]) for r in rows if r["Number of particles"] != ""]
edges = np.array(centres) - 2
edges = np.append(edges, edges[-1] + 4)
mine = np.histogram(d, edges)[0]
nearest_edge = np.min(np.abs(d[:, None] - edges[None, :]))
print(f"   sheet counts {counts} (sum {sum(counts)}); recomputed from all 50 values with bins of width 4 centred on {centres[0]:.0f}..{centres[-1]:.0f}: {[int(x) for x in mine]}")
print(f"   identical: {[int(x) for x in mine] == counts}; nearest value to a bin edge: {nearest_edge:.3f} nm")
print(f"   the same histogram without rows 3-21 would have {int(np.histogram(last, edges)[0].sum())} particles")

print("4. Range and sign")
print(f"   min {d.min()} (row {sheet_row[d.argmin()]}), max {d.max()} (row {sheet_row[d.argmax()]}); all > 0: {bool((d > 0).all())}")
rs = np.random.RandomState(1)
g32 = 12 + 5.5 * rs.standard_normal(32)
print(f"   the seed-1 draw that is skipped (draw 5) is {g32[5]:.4f}; every other draw 0-31 is positive: {bool((np.delete(g32, 5) > 0).all())}")

print("5. Precision and repeated values")
print(f"   all values have at most 3 decimals: {all(len(r['Particle Diameter (nm)'].split('.')[-1]) <= 3 for r in rows)}")
vals, cnt = np.unique(d, return_counts=True)
rep = [(float(v), [int(x) for x in sheet_row[d == v]]) for v, c in zip(vals, cnt) if c > 1]
print(f"   repeated values: {rep} (both inside rows 3-21)")
print(f"   sorted? ascending {bool(np.all(np.diff(d) >= 0))}, descending {bool(np.all(np.diff(d) <= 0))}")

print("6. Layout")
print("   rows 22-26 and 27-52 are adjacent in the sheet; the screen reported only 27-52 (draws 6-31) because draw 5 is missing between the two runs")

print("7. Rows 3-21 against the first 2,000,000 draws of the seed-1 stream (normal(12, 5.5))")
big = 12 + 5.5 * np.random.RandomState(1).standard_normal(2_000_000)
tol = 0.0005 + 1e-9
hits = [np.where(np.abs(big - x) <= tol)[0] for x in first]
run = 0                                   # longest run of consecutive rows found at consecutive draws
for i in range(len(first)):
    cand = set(hits[i].tolist())
    j = i
    while j + 1 < len(first) and any((c + (j + 1 - i)) in set(hits[j + 1].tolist()) for c in cand):
        cand = {c for c in cand if (c + (j + 1 - i)) in set(hits[j + 1].tolist())}
        j += 1
    run = max(run, j - i + 1)
print(f"   each of the 19 values occurs {min(len(h) for h in hits)}-{max(len(h) for h in hits)} times somewhere in 2,000,000 draws (chance, at 3 decimals)")
print(f"   longest run of consecutive rows that also sit at consecutive draws: {run} (a real block would give 19)")
print("   rngdetect screen output for these rows: screen/rows_B3_B21.screen.json (no hit); with all 50: screen/rows_B3_B52.screen.json")
