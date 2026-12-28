"""Part B: state view of the Tier-2 pool and the overlap check on the indicators.

Run from the repository root, after part_a.py: python3 code/part_b.py
"""
import sys

sys.path.insert(0, ".")

import pandas as pd

from part_a import build_clean, tier2_pool, write_results

INDICATORS = ["growth_pct", "literacy_pct", "internet_users_pct", "per_capita_income_inr"]
WARNING_LEVEL = 0.70


def state_table(pool):
    by_state = pool.groupby("state")
    table = pd.DataFrame({
        "districts": by_state["district_id"].count(),
        "mean_growth_pct": by_state["growth_pct"].mean(),
        "mean_literacy_pct": by_state["literacy_pct"].mean(),
        "mean_internet_pct": by_state["internet_users_pct"].mean(),
    })
    return table.sort_values(by="mean_growth_pct", ascending=False)


def main():
    clean, _ = build_clean()
    pool = tier2_pool(clean)

    states = state_table(pool)
    states.to_csv("outputs/part_b_state_table.csv", index_label="state", float_format="%.4f")

    corr = pool[INDICATORS].corr()
    corr.to_csv("outputs/part_b_correlation.csv", index_label="indicator", float_format="%.4f")

    res = {"state_count_tier2": len(states)}
    for name in ("growth", "literacy", "internet"):
        column = f"mean_{name}_pct"
        ranked = states.sort_values(by=column, ascending=False)
        res[f"top_state_by_{name}"] = ranked.index[0]
        res[f"top_state_{name}_pct"] = float(ranked[column].iloc[0])

    res["corr_growth_literacy"] = float(corr.loc["growth_pct", "literacy_pct"])
    res["corr_growth_internet"] = float(corr.loc["growth_pct", "internet_users_pct"])
    res["corr_literacy_internet"] = float(corr.loc["literacy_pct", "internet_users_pct"])
    res["corr_internet_income"] = float(corr.loc["internet_users_pct", "per_capita_income_inr"])
    res["corr_literacy_income"] = float(corr.loc["literacy_pct", "per_capita_income_inr"])

    pairs = []
    for i, a in enumerate(INDICATORS):
        for b in INDICATORS[i + 1:]:
            if abs(corr.loc[a, b]) > WARNING_LEVEL:
                pairs.append(f"{a} & {b}")
    res["pairs_above_0_70"] = "; ".join(pairs) if pairs else "none"
    res["pairs_above_0_70_count"] = len(pairs)
    write_results("outputs/part_b_results.txt", res)


if __name__ == "__main__":
    main()
