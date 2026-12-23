# marksmith 📊

A small student-marks analyser built while learning **NumPy** and **pandas** from scratch.
It loads marks from a CSV, works out averages and grades, ranks students and summarises each group.

## Features

- Subject and student averages
- Letter grades (F to A) with `pd.cut`
- Ranking, best to worst
- Per-group summaries with `groupby`
- `marks.py`: the same ideas in pure NumPy (slicing, masks, broadcasting)

## Run it

```bash
git clone https://github.com/Raheem840/marksmith.git
cd marksmith
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python report.py
```

## Example output

```text
=== All students ===
  name group  maths  programming  networks    average grade
0  S01     A     72           85        64  73.666667     B
1  S02     B     45           52        38  45.000000     F
2  S03     A     90           78        88  85.333333     A
3  S04     B     55           49        61  55.000000     D
4  S05     A     33           67        50  50.000000     D

=== Students per grade ===
grade
F    1
D    2
C    0
B    1
A    1

=== Subject averages per group ===
       maths  programming   networks
group
A       65.0    76.666667  67.333333
B       50.0    50.500000  49.500000
```

## Files

| File | Purpose |
|---|---|
| `marks.csv` | Sample data |
| `report.py` | pandas report |
| `marks.py` | NumPy functions with self-checks |

## What I learned

- `axis` names the direction that collapses
- Slices are views; use `.copy()` to detach
- `groupby` means split, apply, combine

## Roadmap

- [ ] Charts with Matplotlib
- [ ] Predict final marks with scikit-learn

Built with guidance from the free [Python Data Science Handbook](https://jakevdp.github.io/PythonDataScienceHandbook/).