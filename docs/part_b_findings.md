# Part B findings

Numbers come from outputs/part_b_results.txt, outputs/part_b_state_table.csv, outputs/part_b_correlation.csv and outputs/part_a_results.txt.

## (a) Does one state dominate?

No. Tamil Nadu leads on growth (15.7766 percent) and on literacy (81.8444 percent). Kerala leads on internet use (46.9667 percent).

Each leader has a gap. Tamil Nadu's internet use is 33.1392 percent, which is 46.9667 - 33.1392 = 13.8275 points behind Kerala. Kerala's growth is 10.8830 percent, below the Tier-2 average of 11.3003. On literacy the two are almost level: 81.8444 - 81.6444 = 0.2000 points. A brand that picked one state would be giving up something on at least one criterion, so districts should be compared one by one.

## (b) Which indicators overlap, and what we do about it

One pair is above the 0.70 warning level: internet_users_pct and per_capita_income_inr, with a correlation of 0.8077.

Income therefore gets no weight. We keep internet use because digital adoption is one of the three criteria leadership asked for. Income stays in view as a guardrail.

If both were weighted, a well-connected district would be rewarded twice for nearly the same strength. Internet use and income together would pull the ranking much harder than the stated weights suggest, and a fast-growing district with modest internet use would lose its place for the wrong reason.

## (c) Which indicators are close to independent

Growth is close to independent of the other two criteria. Its correlation is -0.0237 with internet use and 0.1664 with literacy. Knowing a district's growth tells you almost nothing about its internet use, so each adds something new to the score.

Literacy and internet use are moderately related at 0.4018. That is well under 0.70, so both can carry a weight, but they are not fully separate.

## (d) Correlation is not causation

A lurking variable such as how urban a district is could raise both school access and network coverage, so a high-literacy district may show high internet use without literacy causing it.

## (e) Limit of using district averages

A district average covers everyone who lives there, while the brand will reach a smaller group, probably the more urban and better connected, so the average can misstate the shoppers it would actually serve.
