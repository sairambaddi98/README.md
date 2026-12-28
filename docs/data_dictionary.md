# Data dictionary

Counts come from outputs/part_a_results.txt unless another file is named.

| Table | Column | Meaning | Unit or allowed values | Owning team | Data-quality risk |
|---|---|---|---|---|---|
| demographics_raw.csv | district_id | District number and join key | Whole number, one per district after duplicates are removed | Data Governance | Unmatched districts: economy_only_rows = 10 rows of the digital-economy table have no demographic record, so those districts can never be shortlisted. The table also had 12 duplicate rows. |
| demographics_raw.csv | state | State the district belongs to | One of 12 state names after cleaning | Data Governance | Inconsistent spelling: 19 different spellings for 12 states. Left alone, one state's average would be split across several names. |
| demographics_raw.csv | district | District name | Text | Data Governance | The same name can be used in more than one state, so matching on the name could join the wrong districts. Use district_id. |
| demographics_raw.csv | city_tier | Size class of the district | Tier-1, Tier-2, Tier-3 | Expansion Strategy | It decides who is in the pool of 107. A district with the wrong tier is either missed or scored against the wrong peers. |
| demographics_raw.csv | population_2011 | Population at the first census | People, whole number above 0 | Census Data Stewardship | It is the denominator of growth_pct, so an undercount here makes growth look higher than it was. |
| demographics_raw.csv | population_2021 | Simulated 2021 population | People, whole number; 0 means not recorded | Census Data Stewardship | Missing values typed as 0: 2 districts. Used as they stand they would show growth of -100 percent, so both are dropped. |
| demographics_raw.csv | literacy_pct | Literate share of the population | Percent, 0 to 100 | Market Research | Impossible values above 100: 3 districts. They were replaced with the median 75.4000, so their literacy is an estimate. |
| demographics_raw.csv | urban_pct | Urban share of the population | Percent, 0 to 100 | Market Research | It is not in the score, so a high-scoring district may still be mostly rural and harder to serve through shops. |
| digital_economy_raw.csv | per_capita_income_inr | Average income per person per year | INR, whole number | Finance | It moves closely with internet use (correlation 0.8077, outputs/part_b_results.txt), so weighting both would count nearly the same thing twice. |
| digital_economy_raw.csv | internet_users_pct | Share of people using the internet | Percent, 0 to 100 | Digital Commerce | Blank cells: 14 of 246 rows. They were filled with the mean 27.9530, which makes those districts look average whatever the truth is. |
| digital_economy_raw.csv | smartphone_users_pct | Share of people using a smartphone | Percent, 0 to 100 | Digital Commerce | Blank cells: 11 of 246 rows, filled with the mean 25.1102. It is not in the score, so it does not affect the shortlist. |
| digital_economy_raw.csv | district_id | District number and join key | Whole number, one per district | Data Governance | Unmatched districts: 246 rows here but only 236 in the join, which leaves economy_only_rows = 10. |
