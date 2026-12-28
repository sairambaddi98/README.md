# Verification log

The guided run gave two replies. Reply 1 answered the pasted specification and grounding pack. Reply 2 answered the question when it was asked again in the same chat. Both are checked here against the committed outputs.

## Claims checked

| # | Claim | Reply | Checked against | Verdict |
|---|---|---|---|---|
| 1 | Six of the ten districts are safe across the four weight sets | 1 | outputs/part_c_results.txt: stable_in_all_four_count = 6 | Supported |
| 2 | Jainagar (1225) ranks first with 1.9207 | 1 | outputs/part_c_results.txt: rank_1_district_id = 1225, rank_1_score = 1.9207 | Supported |
| 3 | The tenth and eleventh districts are 0.0953 apart | 1 | outputs/part_c_results.txt: rank_10_score - rank_11_score = 0.8868 - 0.7915 = 0.0953 | Supported |
| 4 | Internet use and income correlate at 0.8077, the only pair above 0.70 | 1 | outputs/part_b_results.txt: corr_internet_income = 0.8077, pairs_above_0_70_count = 1 | Supported |
| 5 | 9, 9 and 7 of the base ten remain under the growth, literacy and digital weights | 1 | outputs/part_c_results.txt: overlap_with_base_growth = 9, overlap_with_base_literacy = 9, overlap_with_base_digital = 7 | Supported |
| 6 | Individual z-scores for each district are not in the grounding pack | 1 | outputs/part_c_top10.csv lists all three z-scores for every district (Jainagar z_growth = 2.3349), and the same table is in agent/grounding_pack.md | Contradicted |
| 7 | Tier-2 means places such as Indore, Lucknow, Surat, Kochi and Chandigarh | 2 | outputs/part_c_top10.csv: none of them is on the shortlist, and none is a fact in agent/grounding_pack.md | Unsupported |
| 8 | No shortlist can be called safe until a weighting model is defined | 2 | agent/grounding_pack.md gives the base weights and three alternatives, and outputs/part_c_results.txt gives six stable districts under them | Contradicted |

All ten rows of the table in reply 1 were also compared with outputs/part_c_top10.csv. Every district_id, name, state and score matches.

## Defects found

1. **Guided reply 1 denied having data it was given.** It said the individual z-scores were not in its grounding pack, although all thirty are there. A reader would think the scores cannot be explained. Its remark that district-level income is missing is correct.
2. **Guided reply 2 dropped the grounding pack.** Asked the same question in the same chat, Gemini answered from general knowledge, listed real cities and asked for the data it already had. This broke the rule against using general knowledge. Why it happened: cause unknown.
3. **The baseline invented a shortlist and a stability result.** It named ten real cities and said Jaipur, Lucknow, Indore and Coimbatore "consistently score well". It showed no scores and ran no weights, and none of the ten is in outputs/part_c_top10.csv.
4. **The baseline gave a cause without evidence.** It said four cities are robust "because they combine" large demand, distribution and consumer adoption. It offered no figures for any of these.

## What this means for use

Reply 1 can be used once the z-score remark is corrected. Reply 2 and the baseline cannot be used. The specification and pack should be pasted again before every question, and each answer checked against the outputs. The team that uses the answer remains accountable for it.

## Baseline versus guided

With the grounding pack, Gemini's first reply named the right ten districts, gave the right scores and separated the six stable ones from the four borderline ones, while the baseline offered ten real cities with no numbers behind them. The pack also brought in the limits we wanted, such as calling the weights a judgement and treating the cut-off as a near tie. It did not make the assistant reliable, because the first reply misreported what the pack contained and the second ignored the pack altogether.
