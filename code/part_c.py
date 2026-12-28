"""Part C: score the Tier-2 pool, write the shortlist, test it under other weights.

Run from the repository root, after part_a.py and part_b.py: python3 code/part_c.py
"""
import sys

sys.path.insert(0, ".")

from helpers import count_distinct
from part_a import build_clean, tier2_pool, write_results

CRITERIA = {
    "z_growth": "growth_pct",
    "z_literacy": "literacy_pct",
    "z_internet": "internet_users_pct",
}
BASE_WEIGHTS = (0.40, 0.30, 0.30)
ALTERNATIVES = {
    "growth": (0.60, 0.20, 0.20),
    "literacy": (0.20, 0.50, 0.30),
    "digital": (0.25, 0.25, 0.50),
}


def rank(pool, weights):
    """Return the pool with a score column, best district first."""
    scored = pool.copy()
    w_growth, w_literacy, w_internet = weights
    scored["score"] = (
        w_growth * scored["z_growth"]
        + w_literacy * scored["z_literacy"]
        + w_internet * scored["z_internet"]
    )
    return scored.sort_values(by="score", ascending=False)


def main():
    clean, _ = build_clean()
    pool = tier2_pool(clean)
    for z_name, column in CRITERIA.items():
        pool[z_name] = (pool[column] - pool[column].mean()) / pool[column].std()

    base = rank(pool, BASE_WEIGHTS)
    top10 = base.head(10)
    columns = ["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]
    top10[columns].to_csv("outputs/part_c_top10.csv", index=False, float_format="%.4f")

    res = {}
    for position in (1, 2, 3, 10):
        row = base.iloc[position - 1]
        res[f"rank_{position}_district_id"] = int(row["district_id"])
        res[f"rank_{position}_score"] = float(row["score"])
    res["rank_11_score"] = float(base.iloc[10]["score"])

    base_ids = set(top10["district_id"])
    stable = set(base_ids)
    for name, weights in ALTERNATIVES.items():
        alternative_ids = set(rank(pool, weights).head(10)["district_id"])
        res[f"overlap_with_base_{name}"] = len(base_ids & alternative_ids)
        stable &= alternative_ids
    res["stable_in_all_four_count"] = len(stable)
    res["stable_in_all_four_ids"] = "; ".join(str(i) for i in sorted(stable)) if stable else "none"
    res["top10_states_distinct"] = count_distinct(top10["state"])
    write_results("outputs/part_c_results.txt", res)


if __name__ == "__main__":
    main()
