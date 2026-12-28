# KPI tree: launch attractiveness of the shortlist

## The tree

- **North Star: mean weighted score of the ten shortlisted districts = 1.2813**
  - Influencing metric 1: mean z_growth of the shortlist = 1.5227 (weight 0.40)
  - Influencing metric 2: mean z_literacy of the shortlist = 1.2624 (weight 0.30)
  - Influencing metric 3: mean z_internet of the shortlist = 0.9782 (weight 0.30)
  - Guardrail 1: tier2_mean_income_inr = INR 85338.1682
  - Guardrail 2: share of imputed internet values = 5.69%
  - Guardrail 3: districts lost to the join = 10
  - Guardrail 4: districts lost to the zero-population rule = 2

## North Star

| Metric | Formula | Value | Source | Owner |
|---|---|---|---|---|
| Launch attractiveness | sum of the ten scores / 10 = 12.8126 / 10 | 1.2813 | score column, outputs/part_c_top10.csv | Expansion Strategy |

A score of 0 is an average Tier-2 district. The shortlist sits 1.2813 above that on the weighted scale.

## Influencing metrics

All three are means over the ten rows of outputs/part_c_top10.csv.

| Metric | Formula | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Mean z_growth | sum of z_growth / 10 = 15.2267 / 10 | 1.5227 | It has the largest weight, so a rise of 0.10 lifts the North Star by 0.04. | Market Research |
| Mean z_literacy | sum of z_literacy / 10 = 12.6242 / 10 | 1.2624 | A rise of 0.10 lifts the North Star by 0.03. | Regional Marketing |
| Mean z_internet | sum of z_internet / 10 = 9.7818 / 10 | 0.9782 | A rise of 0.10 lifts the North Star by 0.03, and it is the lowest of the three, so it has the most room. | Digital Commerce |

The brand cannot change a district's census growth or literacy. Each owner moves its metric through the districts it puts forward and the quality of the figures behind them.

**Check:** 0.40 × 1.5227 + 0.30 × 1.2624 + 0.30 × 0.9782 = 0.6091 + 0.3787 + 0.2935 = 1.2813, which is the North Star.

**Why better pool averages would not help:** z-scores are centred on the pool means, so tier2_mean_growth_pct (11.3003), tier2_mean_literacy_pct (75.5271) and tier2_mean_internet_pct (27.3951) only set the zero point, and if every district rose by the same amount no score would change.

## Guardrails

| Guardrail | Arithmetic and source | Value | How pushing the North Star could damage it | Owner |
|---|---|---|---|---|
| Mean Tier-2 income | tier2_mean_income_inr, outputs/part_a_results.txt | INR 85338.1682 | Income is not in the score, so chasing a higher score can bring in districts where people cannot afford the product. | Finance |
| Share of imputed internet values | blank_internet / economy_rows = 14 / 246 | 0.0569 (5.69%) | Filling more blanks keeps more districts in the race, but part of the score then rests on an average instead of a measurement. | Data Engineering |
| Districts lost to the join | economy_only_rows = economy_rows - inner_merge_rows = 246 - 236 | 10 | Scoring only the districts with complete records gives a tidy list, but a good district may never have been looked at. | Data Governance |
| Districts lost to the zero-population rule | inner_merge_rows - rows_after_dropping_zero_population = 236 - 234 | 2 | Growth has the largest weight, so there is a temptation to drop or guess awkward population figures and lose real candidates. | Census Data Stewardship |

## What kind of tree this is

The tree is descriptive, because it reports what the 2011 and 2021 figures already show. Part C adds the prescriptive step: it applies the weights, recommends ten districts and tests whether that recommendation holds when the weights change.
