# Reproducing data in "Photo-electrochemical reduction of PFAS in complex water matrices" with a random number generator

**Summary**

- In the Source Data workbook, sheet `Fig. 1c`, column "Particle Diameter (nm)", **31 values (cells B22:B52) equal the output of one seeded NumPy generator**, to the printed 3 decimals: `np.random.seed(1); np.random.normal(12, 5.5, 32)`, keeping the positive draws in order.
- The paper presents the column as the Pd nanoparticle diameters measured by STEM: "The average diameter of Pd NPs is 11.6 nm." It does not say the values were generated or simulated.
- The column has 50 values. The other 19 (B3:B21) are not reproduced. The paper's mean (11.6 nm), SD (5.48 nm) and n = 50, and the histogram beside the data, all use all 50 values.
- Draw 5 of the stream is negative (−0.658). It is absent from the column, and the next draws follow in order.

## Paper

Guan, Y., Jain, A., Xu, X., Meese, A. F., Yan, Y., Kim, J.-H., Muhich, C., Yang, Y. "Photo-electrochemical reduction of PFAS in complex water matrices." *Nature Communications* 17, article 4550 (2026).
DOI: [10.1038/s41467-026-71263-9](https://doi.org/10.1038/s41467-026-71263-9) · Europe PMC: [PMC13194961](https://europepmc.org/article/PMC/PMC13194961)

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

Source Data file `41467_2026_71263_MOESM5_ESM.xlsx`, sheet `Fig. 1c` (kept in `sources/`, not redistributed; transcribed in full to `Nature-Communications-2026-PMC13194961-10.1038--s41467-026-71263-9-pd-particle-diameters.csv`). It has three columns: "Particle Diameter (nm)" (50 values, B3:B52), "Bin Center" (0, 4, …, 24) and "Number of particles" (1, 7, 14, 11, 9, 7, 1).

What the paper says (Results, "Catalyst design, electrode synthesis, and characterization"):

- "Scanning transmission electron microscopy (STEM; Fig. 1c) imaging confirmed the presence of Pd nanoparticles (NPs)" and, two sentences later, "The average diameter of Pd NPs is 11.6 nm."
- Fig. 1 legend: "c STEM image, electron diffraction pattern, and Pd particle size distribution of Pd-TiO2 catalyst powders."
- Figure 1c itself (PDF, page 3) carries the label "D = 11.60 ± 5.48 (nm)" and "(n = 50)" above a histogram of "Number of particles" against "D (nm)".
- Methods: "STEM images were performed using a Cs-Corrected Jeol 2100FC Microscopy operating at 200 kV." The Methods do not describe how diameters were measured.
- Data availability: "Source data underlying the plots, bar charts, and dot figures are provided as Source Data files."

The Methods, captions and data availability statement say nothing about simulated, random or illustrative values for this panel. The word "simulated" in the paper refers to DFT calculations and to simulated firefighting cleaning solutions.

## Finding

```python
import numpy as np
np.random.seed(1)
d = np.random.normal(12, 5.5, 32)   # mean 12 nm, SD 5.5 nm
d = d[d > 0]                        # one draw (number 5, -0.658) is negative and is dropped
# d[0:5]  -> cells B22:B26,  d[5:31] -> cells B27:B52,  rounded to 3 decimals
```

- **Distribution.** Normal with mean 12 and SD 5.5. The fitted parameters are within 0.001% of these round numbers. Published values run 0.669 to 23.904.
- **Stream positions.** Draws 0–4 are B22:B26 and draws 6–31 are B27:B52. Draw 5 is skipped, because it is negative. The screen reported only the second run (26 values); the first five come from extending the same stream backwards.
- **Not claimed.** B3:B21 (19 values) are not reproduced; see "Not explained".
- **Derived columns.** The "Bin Center" and "Number of particles" columns are counts of the 50 values in bins of width 4 and are not generated; they follow from the data (check 3).
- **The paper does not say** that these values were simulated or generated.

Run `python replay.py`. It prints:

```
31 of 31 claimed values reproduced (B3:B21, 19 values, not claimed).
```

## Published vs generated values

Built from `compare.csv` (the full 31 rows are there; generated values are shown rounded as printed, the exact output is in the file).

<table>
<tr><th rowspan="2">Sheet row</th><th rowspan="2">Draw</th><th colspan="2">Particle Diameter (nm)</th></tr>
<tr><th>published</th><th>generated</th></tr>
<tr><td>B22</td><td>0</td><td>20.934</td><td>20.934</td></tr>
<tr><td>B23</td><td>1</td><td>8.635</td><td>8.635</td></tr>
<tr><td>B24</td><td>2</td><td>9.095</td><td>9.095</td></tr>
<tr><td>B25</td><td>3</td><td>6.099</td><td>6.099</td></tr>
<tr><td>B26</td><td>4</td><td>16.760</td><td>16.760</td></tr>
<tr><td>B27</td><td>6</td><td>21.596</td><td>21.596</td></tr>
<tr><td>B28</td><td>7</td><td>7.813</td><td>7.813</td></tr>
<tr><td>B29</td><td>8</td><td>13.755</td><td>13.755</td></tr>
<tr><td colspan="4">… (rows 30–50 in <code>compare.csv</code>)</td></tr>
<tr><td>B51</td><td>30</td><td>8.196</td><td>8.196</td></tr>
<tr><td>B52</td><td>31</td><td>9.818</td><td>9.818</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **The summary statistics use all 50 rows.** Mean of B3:B52 = 11.596 (text: 11.6; figure label: 11.60). SD with denominator n = 5.480 (label: 5.48; the n−1 SD is 5.536). n = 50, as labelled.
2. **The 31 reproduced values alone do not give the paper's numbers.** Their mean is 11.896 (not 11.6) and n = 31. B3:B21 alone have mean 11.105.
3. **The histogram follows from the 50 values.** Counting them in bins of width 4 centred on 0, 4, …, 24 gives 1, 7, 14, 11, 9, 7, 1, identical to the sheet. The nearest value to a bin edge is 0.046 nm away.
4. **The dropped draw.** Draw 5 (−0.6585) is the only non-positive draw among draws 0–31, and the column has no value at or below 0 (minimum 0.669, row 32, which is draw 11).
5. **A repeated value.** 5.903 occurs twice, in B3 and B16 (both in the not-reproduced block). No other value repeats.
6. All values have 3 decimals; the column is not sorted.

## Not explained

- **B3:B21 (19 values).** Not reproduced by seed 1 at any position in the first 2,000,000 draws (the longest run of consecutive rows at consecutive draws is 2, check 7), and `rngdetect screen` of these 19 values against its index (all generators and 1,104 seeds) reported no hit (`screen/rows_B3_B21.screen.json`). They may be measured values, or come from a generator or parameters outside that index; 19 values is also a short sequence for such a search. This analysis cannot tell.
- **Why the 31 values sit below the 19 in the sheet**, and why a negative draw is absent. The match shows that the 31 values equal generator output; it does not show how the values entered the sheet, or whether the block was combined with measured values.
- **Whether the figure image** was drawn from these 50 values. Its label and the plotted counts (read off the PDF page) agree with them (checks 1 and 3), but the image's individual points were not digitised.

## Open checks

- The authors' original STEM measurement files, and the Transparent Peer Review file, were not examined.
- No earlier version (thesis, preprint) of the work was searched for in this reproduction.
- Other sheets of the workbook: the screen run recorded 76 sequences tested and one finding (the screen's run record); no further sheet was examined by hand.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2026_71263_MOESM5_ESM.xlsx [Fig. 1c], column 'Particle Diameter (nm)' | `np.random.seed(1)`, then `np.random.normal(12, 5.5, 32)` | — | 6–31 | 26 of 26 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `Nature-Communications-2026-PMC13194961-10.1038--s41467-026-71263-9-pd-particle-diameters.csv` | the whole `Fig. 1c` sheet as published |
| `replay.py` | regenerates B22:B52 with NumPy, writes `compare.csv`, exits non-zero on any mismatch |
| `compare.csv` | row, draw number, published, generated (exact), diff |
| `checks.py` | the supporting observations above, and the search of rows B3:B21 against the seed-1 stream |
| `screen/` | `rngdetect screen` inputs and outputs for B3:B21 and B3:B52, and the run metadata |
| `requirements.txt` | `numpy` |
| `sources/` | the downloaded Source Data workbook (gitignored, not pushed) |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgements). "This material is based upon work supported by the National Alliance for Water Innovation (NAWI), funded by the U.S. Department of Energy, Office of Energy Efficiency and Renewable Energy (EERE), Advanced Manufacturing Office, under Funding Opportunity Announcement Number DE-FOA-0001905 (Y.Yang, C.M., Y.G., A.J., and Y. Yan). The views expressed herein do not necessarily represent the views of the U.S. Department of Energy or the United States Government. X.X. acknowledges the support of the New York State Center of Excellence Healthy Water Solutions under project number C240175. Opinions, results, findings, and/or interpretations of data contained therein are the responsibility of the co-authors and do not necessarily represent the opinions, interpretations, or policy of the New York State. This work was also supported by the Environmental Security Technology Certification Program (ESTCP) under project number ER24-8922 (Y. Yang)."
