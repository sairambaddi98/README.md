# Chart specification

## Chart 1: the shortlist

- **Question:** which ten districts score highest, and which hold up when the weights change?
- **Type and rule:** horizontal bar chart, sorted from highest to lowest. The rule is comparison: one number compared across named items, and bars on a shared baseline are the easiest lengths to judge.
- **Axes:** horizontal axis is the launch score (weighted z-score, no unit). Vertical axis is the district name with its state.
- **Baseline:** starts at zero, where zero means an average Tier-2 district. If the axis started at 0.80, Jainagar's bar would look (1.9207 - 0.8868) / (0.8868 - 0.80) = 11.91, or 1191 percent, longer than Ramwada's. The real difference is (1.9207 - 0.8868) / 0.8868 = 1.17, or 117 percent. That is a lie factor of about 11.91 / 1.17 = 10.2, a heavy exaggeration.
- **Colour:** two hues for two categories, blue for stable and orange for borderline. The pair is safe for colour-blind readers, and the status is also written beside each bar. No rainbow.

Values from outputs/part_c_top10.csv, status from stable_in_all_four_ids in outputs/part_c_results.txt:

| District | State | Score | Status |
|---|---|---|---|
| Jainagar (1225) | West Bengal | 1.9207 | Stable |
| Jaigarh (1130) | Tamil Nadu | 1.5845 | Stable |
| Surnagar (1150) | Kerala | 1.5521 | Stable |
| Shivgarh (1146) | Kerala | 1.3984 | Stable |
| Devora (1123) | Tamil Nadu | 1.2279 | Stable |
| Devganj (1148) | Kerala | 1.1946 | Stable |
| Bhaur (1210) | Odisha | 1.0724 | Borderline |
| Lakpally (1125) | Tamil Nadu | 1.0523 | Borderline |
| Laknagar (1142) | Kerala | 0.9229 | Borderline |
| Ramwada (1167) | Punjab | 0.8868 | Borderline |

## Chart 2: do the indicators overlap?

- **Question:** which indicators measure nearly the same thing and should not both be weighted?
- **Type and rule:** correlation heatmap with the value printed in each cell. The rule is relationship: it shows how strongly each pair moves together.
- **Axes:** the same four indicators on both axes. Cells are correlation coefficients, no unit, from -1 to 1.
- **Baseline:** there are no bars, so no length baseline applies. The colour scale is fixed from -1 to 1 with zero as the neutral midpoint. Stretching it to fit only the values present would make weak links such as 0.1664 look strong, which is the same exaggeration a lie factor above 1 describes.
- **Colour:** blue for positive and orange for negative, with saturation rising with the size of the correlation. A dark outline marks pairs above 0.70. Safe for colour-blind readers, no rainbow.

Values from outputs/part_b_correlation.csv:

| Indicator | growth_pct | literacy_pct | internet_users_pct | per_capita_income_inr |
|---|---|---|---|---|
| growth_pct | 1.0000 | 0.1664 | -0.0237 | 0.0356 |
| literacy_pct | 0.1664 | 1.0000 | 0.4018 | 0.3111 |
| internet_users_pct | -0.0237 | 0.4018 | 1.0000 | 0.8077 |
| per_capita_income_inr | 0.0356 | 0.3111 | 0.8077 | 1.0000 |

## Chart 3: how the states compare

- **Question:** does one state lead on growth, literacy and internet use together?
- **Type and rule:** three bar panels side by side, one per indicator, with the states in the same order in each. The rule is comparison across categories. Separate panels are used because literacy near 80 percent would squash growth near 10 percent on a shared axis.
- **Axes:** vertical axis is the state, sorted by mean growth. Horizontal axis is the Tier-2 district mean in percent, with its own range in each panel.
- **Baseline:** zero in all three panels. Literacy runs only from 70.6889 to 81.8444, so a cut axis would make a modest gap look huge and push the lie factor above 1.
- **Colour:** one blue at the same strength for every bar, because position already names the state. A selected state is shown in orange. No rainbow.

Values from outputs/part_b_state_table.csv:

| State | Districts | Mean growth (%) | Mean literacy (%) | Mean internet use (%) |
|---|---|---|---|---|
| Tamil Nadu | 9 | 15.7766 | 81.8444 | 33.1392 |
| Odisha | 9 | 13.3074 | 76.6111 | 21.3281 |
| West Bengal | 9 | 12.2599 | 76.3333 | 29.6111 |
| Madhya Pradesh | 8 | 11.7846 | 73.1000 | 20.8625 |
| Rajasthan | 9 | 11.0295 | 70.6889 | 18.9556 |
| Kerala | 9 | 10.8830 | 81.6444 | 46.9667 |
| Punjab | 9 | 10.7597 | 73.3111 | 32.7562 |
| Gujarat | 9 | 10.4663 | 73.8333 | 30.2111 |
| Uttar Pradesh | 9 | 9.9677 | 76.0778 | 23.3111 |
| Karnataka | 9 | 9.9246 | 74.8778 | 26.2778 |
| Maharashtra | 9 | 9.7517 | 73.5667 | 29.1066 |
| Bihar | 9 | 9.7468 | 74.1667 | 15.4889 |

## On one dashboard

The layout is tiled, so nothing overlaps and it resizes cleanly. Chart 1 takes the full width at the top because it carries the decision. Chart 3 sits below on the left and Chart 2 below on the right. Chart 3 acts as the filter: clicking a state narrows Chart 1 to that state's shortlisted districts, and states with none show an empty chart with a note saying so. Chart 2 ignores the click, because its correlations were computed over all 107 Tier-2 districts and eight or nine districts are too few to recompute them. The reader gets one filter of their own, stable or borderline, which applies to Chart 1.
