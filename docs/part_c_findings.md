# Part C findings: the shortlist

Numbers come from outputs/part_c_top10.csv and outputs/part_c_results.txt unless another file is named.

## (a) The ten districts

| Rank | district_id | District | State | Score | Status |
|---|---|---|---|---|---|
| 1 | 1225 | Jainagar | West Bengal | 1.9207 | Stable |
| 2 | 1130 | Jaigarh | Tamil Nadu | 1.5845 | Stable |
| 3 | 1150 | Surnagar | Kerala | 1.5521 | Stable |
| 4 | 1146 | Shivgarh | Kerala | 1.3984 | Stable |
| 5 | 1123 | Devora | Tamil Nadu | 1.2279 | Stable |
| 6 | 1148 | Devganj | Kerala | 1.1946 | Stable |
| 7 | 1210 | Bhaur | Odisha | 1.0724 | Borderline |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.0523 | Borderline |
| 9 | 1142 | Laknagar | Kerala | 0.9229 | Borderline |
| 10 | 1167 | Ramwada | Punjab | 0.8868 | Borderline |

## (b) Stable and borderline

Six districts stay in the top ten under the base weights and all three alternatives: 1123, 1130, 1146, 1148, 1150 and 1225. They are also the top six on the base score. Planning can start on these now.

The other four, 1210, 1125, 1142 and 1167, drop out under at least one alternative. Nine of the ten survive the growth weights, nine survive the literacy weights, and seven survive the digital weights. Giving more weight to internet use is what shakes the list most.

The reasons show in their z-scores:

- **Bhaur (1210)** and **Ramwada (1167)** are strong on growth (2.1119 and 1.5425) but below the pool average on internet use (-0.8608 and -0.3687).
- **Laknagar (1142)** is the reverse, with internet use at 2.2239 and growth at only 0.2970.
- **Lakpally (1125)** has a blank internet value in the raw file. It was filled with the overall mean of 27.9530 percent (outputs/part_a_results.txt), so its place rests partly on an estimate.

These four should be treated as options. Check them on the ground first, and commit money only if the check supports it.

## (c) The cut-off

The tenth district scores 0.8868 and the eleventh 0.7915, a gap of 0.8868 - 0.7915 = 0.0953, which is small beside the 1.9207 - 0.8868 = 1.0339 between first and tenth, so the line at ten is a convenient place to stop and the eleventh district is a fair reserve.

## (d) Spread across states

The shortlist covers 5 states: Kerala with four districts, Tamil Nadu with three, and West Bengal, Odisha and Punjab with one each. The risk is cost. Three states would need their own distribution, language and local marketing for a single district each, and that is hard to recover from one launch.

## (e) Caveats

- **The weights are a judgement.** 0.40, 0.30 and 0.30 say what leadership cares about. The data did not produce them, and the alternative weights we tested change up to three of the ten names (10 - 7 = 3 under the digital weights).
- **Correlation is not causation.** Internet use and income move together (0.8077, outputs/part_b_results.txt), but that does not show that either one causes the other, or that a high score will lead to sales.
- **The data has limits.** These are district averages, growth covers one census interval, and all the values are simulated. The list shows how the method works and is not advice about real places.
