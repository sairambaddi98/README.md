# Grounding pack

## Grounding data

Treat these as true. The data is synthetic and the districts are invented.

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Tier-2 districts scored after cleaning | 107 | outputs/part_a_results.txt |
| 2 | Duplicate demographic rows removed | 12 | outputs/part_a_results.txt |
| 3 | Blank internet values filled with the mean | 14 of 246 rows | outputs/part_a_results.txt |
| 4 | Tier-2 mean growth, literacy and internet use | 11.3003, 75.5271 and 27.3951 percent | outputs/part_a_results.txt |
| 5 | Tier-2 mean income per person per year | INR 85338.1682 | outputs/part_a_results.txt |
| 6 | Correlation of internet use and income, the only pair above 0.70 | 0.8077 | outputs/part_b_results.txt |
| 7 | Top state by growth and by literacy | Tamil Nadu, 15.7766 and 81.8444 percent | outputs/part_b_results.txt |
| 8 | Top state by internet use | Kerala, 46.9667 percent | outputs/part_b_results.txt |
| 9 | Districts in the top ten under the base weights and all three alternatives | 6: 1123, 1130, 1146, 1148, 1150, 1225 | outputs/part_c_results.txt |
| 10 | How many of the base ten remain under the growth, literacy and digital weights | 9, 9 and 7 | outputs/part_c_results.txt |
| 11 | Score of the tenth and the eleventh district | 0.8868 and 0.7915 | outputs/part_c_results.txt |
| 12 | States covered by the shortlist | 5 | outputs/part_c_results.txt |

Final ranking, from outputs/part_c_top10.csv:

| Rank | district_id | District | State | z_growth | z_literacy | z_internet | Score |
|---|---|---|---|---|---|---|---|
| 1 | 1225 | Jainagar | West Bengal | 2.3349 | 2.1200 | 1.1693 | 1.9207 |
| 2 | 1130 | Jaigarh | Tamil Nadu | 2.4970 | 1.3896 | 0.5629 | 1.5845 |
| 3 | 1150 | Surnagar | Kerala | 1.4684 | 1.1326 | 2.0833 | 1.5521 |
| 4 | 1146 | Shivgarh | Kerala | 0.2341 | 1.6331 | 2.7161 | 1.3984 |
| 5 | 1123 | Devora | Tamil Nadu | 1.4711 | 0.6456 | 1.4857 | 1.2279 |
| 6 | 1148 | Devganj | Kerala | 1.4948 | 1.2678 | 0.7211 | 1.1946 |
| 7 | 1210 | Bhaur | Odisha | 2.1119 | 1.6195 | -0.8608 | 1.0724 |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.7750 | 1.0920 | 0.0490 | 1.0523 |
| 9 | 1142 | Laknagar | Kerala | 0.2970 | 0.4562 | 2.2239 | 0.9229 |
| 10 | 1167 | Ramwada | Punjab | 1.5425 | 1.2678 | -0.3687 | 0.8868 |

Base weights are 0.40 growth, 0.30 literacy and 0.30 internet use. The alternatives, in the same order, are growth (0.60, 0.20, 0.20), literacy (0.20, 0.50, 0.30) and digital (0.25, 0.25, 0.50).

## Decision guidelines

1. Read the ranking together with the stability test. A district is safe only if it is in the top ten under all four weight sets. Otherwise call it borderline, whatever its rank.
2. "Safe" means safe under the four weight sets tested. It does not cover every possible weighting, and it does not mean safe as an investment.
3. Treat a small score gap as a near tie. The gap between tenth and eleventh is 0.0953, so do not call the tenth district clearly better.
4. Never weight two indicators whose correlation is above 0.70. Income is left out of the score for this reason and is checked separately.
5. Never recommend a district on one number alone. Look at all three z-scores, then income and conditions on the ground.
6. The weights are a judgement. Say so whenever the shortlist is presented.
