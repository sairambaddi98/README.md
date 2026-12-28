"""Part A: fingerprint the raw files, clean and join them, build the Tier-2 pool.

Run from the repository root: python3 code/part_a.py
"""
import sys

sys.path.insert(0, ".")

import pandas as pd

from helpers import count_distinct, drop_exact_duplicates, fmt, load_csv

STATE_SYNONYMS = {
    "m.p.": "Madhya Pradesh",
    "u.p.": "Uttar Pradesh",
    "tamilnadu": "Tamil Nadu",
    "w. bengal": "West Bengal",
}


def standardise_state(raw):
    text = raw.strip().lower()
    return STATE_SYNONYMS.get(text, text.title())


def write_results(path, results):
    """Write one 'key = value' line per result, in insertion order."""
    with open(path, "w") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")


def fingerprint_lines():
    demo = load_csv("data/demographics_raw.csv")
    econ = load_csv("data/digital_economy_raw.csv")
    return [
        f"demographics_raw.csv rows = {len(demo)}",
        f"digital_economy_raw.csv rows = {len(econ)}",
        f"sum of population_2011 = {int(demo['population_2011'].sum())}",
        f"sum of per_capita_income_inr = {int(econ['per_capita_income_inr'].sum())}",
    ]


def build_clean():
    """Apply the pinned cleaning rules in order. Returns (clean table, results so far)."""
    res = {}
    demo_raw = load_csv("data/demographics_raw.csv")
    econ = load_csv("data/digital_economy_raw.csv")

    # 1. exact duplicates
    demo = drop_exact_duplicates(demo_raw).copy()
    res["raw_demographic_rows"] = len(demo_raw)
    res["duplicate_rows"] = len(demo_raw) - len(demo)
    res["demographic_rows_after_dedupe"] = len(demo)

    # 2. count the defects before touching any value
    res["distinct_state_spellings_before"] = count_distinct(demo["state"])
    impossible = demo["literacy_pct"] > 100
    zero_population = int((demo["population_2021"] == 0).sum())
    blank_internet = int(econ["internet_users_pct"].isna().sum())
    blank_smartphone = int(econ["smartphone_users_pct"].isna().sum())

    # 3. one spelling per state
    demo["state"] = demo["state"].map(standardise_state)
    res["distinct_state_after"] = count_distinct(demo["state"])
    res["impossible_literacy"] = int(impossible.sum())
    res["zero_population_2021"] = zero_population

    # 4. impossible literacy becomes the median of the valid values
    median_literacy = float(demo.loc[~impossible, "literacy_pct"].median())
    demo.loc[impossible, "literacy_pct"] = median_literacy
    res["median_valid_literacy"] = median_literacy

    # 5. blank digital indicators become the observed mean
    mean_internet = float(econ["internet_users_pct"].mean())
    mean_smartphone = float(econ["smartphone_users_pct"].mean())
    econ["internet_users_pct"] = econ["internet_users_pct"].fillna(mean_internet)
    econ["smartphone_users_pct"] = econ["smartphone_users_pct"].fillna(mean_smartphone)
    res["blank_internet"] = blank_internet
    res["blank_smartphone"] = blank_smartphone
    res["mean_internet_observed"] = mean_internet
    res["mean_smartphone_observed"] = mean_smartphone

    # 6. keep the districts present in both tables
    joined = pd.merge(demo, econ, on="district_id", how="inner")
    res["economy_rows"] = len(econ)
    res["inner_merge_rows"] = len(joined)
    res["economy_only_rows"] = len(econ) - len(joined)

    # 7. no growth rate without a 2021 population
    clean = joined[joined["population_2021"] > 0].copy()
    res["rows_after_dropping_zero_population"] = len(clean)

    # 8. growth between the two censuses
    clean["growth_pct"] = (
        (clean["population_2021"] - clean["population_2011"]) / clean["population_2011"] * 100
    )
    return clean, res


def tier2_pool(clean):
    """9. The pool every later Part uses."""
    return clean[clean["city_tier"] == "Tier-2"].copy()


def main():
    lines = fingerprint_lines()
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(lines) + "\n")

    clean, res = build_clean()
    pool = tier2_pool(clean)
    for n in (1, 2, 3):
        res[f"districts_Tier_{n}"] = int((clean["city_tier"] == f"Tier-{n}").sum())
    res["tier2_mean_growth_pct"] = float(pool["growth_pct"].mean())
    res["tier2_mean_literacy_pct"] = float(pool["literacy_pct"].mean())
    res["tier2_mean_internet_pct"] = float(pool["internet_users_pct"].mean())
    res["tier2_mean_income_inr"] = float(pool["per_capita_income_inr"].mean())
    write_results("outputs/part_a_results.txt", res)
    print("\n".join(lines))


if __name__ == "__main__":
    main()
