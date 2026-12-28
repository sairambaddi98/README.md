# India Tier-2 Opportunity Map

Which ten Tier-2 districts should a consumer brand launch in next year? This project cleans two messy tables, scores 107 districts on population growth, literacy and internet use, and tests the list under four sets of weights. Six districts hold their place every time and four are borderline. The data is synthetic and describes no real district.

The shortlist is in `outputs/part_c_top10.csv`, the reading of it is in `docs/part_c_findings.md`, and the one-page version for leadership is `docs/executive_memo.md`.

## How to run it

Run everything from the repository root, in this order:

```
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

The committed outputs were produced with Python 3.13 and the versions in `requirements.txt`. `generate_data.py` writes the two raw files into `data/`, which is not committed. The three scripts rewrite every file in `outputs/`.

## Fingerprint

```
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

The same lines are in `outputs/fingerprint.txt`.

## Why each cleaning rule is reasonable

1. **Duplicates.** An exact copy of a row adds no information and would count a district twice, so the 12 copies are dropped, while a blank is kept because the rest of that row is still real data.
2. **Counting defects first.** Defects are counted before any repair because once a value is replaced nobody can tell how many were wrong.
3. **State spelling.** 19 spellings stand for 12 states, and without one spelling per state the state averages would be split across several names.
4. **Impossible literacy.** A share above 100 percent cannot be true, and the median (75.4000) is a safe replacement because a few extreme values do not pull it.
5. **Blank digital indicators.** Filling with the observed mean keeps the district in the analysis and leaves the column average where it was, although it hides how that district really differs.
6. **Inner join.** A district needs both demographic and digital figures to be scored, so the 10 economy rows with no demographic record are left out and counted.
7. **Zero population.** A zero here means "not recorded", and using it would show a fall of 100 percent, so the 2 districts are dropped.
8. **Growth rate.** Growth as a percentage of the 2011 population lets small and large districts be compared.
9. **Tier-2 pool.** The decision is about Tier-2 launches, so averages and z-scores are taken over the 107 Tier-2 districts only.

**Computed before replacing anything:** the literacy median (75.4000) comes from the valid values of the de-duplicated demographic table. The internet mean (27.9530) and the smartphone mean (25.1102) come from the non-blank cells of the whole digital-economy table, before the join.

## Where things are

| Part | Code | Outputs | Written answers |
|---|---|---|---|
| A | code/part_a.py | outputs/fingerprint.txt, outputs/part_a_results.txt | docs/kpi_tree.md, docs/data_dictionary.md |
| B | code/part_b.py | outputs/part_b_results.txt, outputs/part_b_state_table.csv, outputs/part_b_correlation.csv | docs/part_b_findings.md |
| C | code/part_c.py | outputs/part_c_results.txt, outputs/part_c_top10.csv | docs/part_c_findings.md |
| D | none | none | docs/chart_spec.md, docs/executive_memo.md and the agent/ folder |

## AI help

- `generate_data.py` and `helpers.py` are the scripts provided with the brief, unchanged.
- `code/part_a.py`, `code/part_b.py` and `code/part_c.py` were drafted with an AI assistant (Claude), following the rules pinned in the brief.
- The written answers in `docs/` and `agent/` were also drafted with Claude, from the numbers in `outputs/`.
- The two Part D chats were run in the free version of Google Gemini, signed out, on 28 December 2026. Claude entered the messages in the browser and copied the replies. They are in `agent/baseline_run.md` and `agent/run_1.md`.
- Every number comes from running the code in this repository.
