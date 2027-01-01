import sys

sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, welch_test
from part_a import run_part_a


def summarise_group(df, key_col):
    grouped = df.groupby(key_col)
    table = pd.DataFrame(
        {
            "orders": grouped["on_time"].count(),
            "on_time_pct": grouped["on_time"].mean() * 100.0,
            "mean_delivery_min": grouped["delivery_min"].mean(),
        }
    ).sort_values(by="on_time_pct", ascending=True)
    return table


def run_part_b(clean_df):
    df = clean_df.copy()
    df["cell"] = df["cluster"] + " | " + df["band"]

    cell_all = summarise_group(df, "cell")
    cell_table = cell_all[cell_all["orders"] >= 150].copy()
    band_table = summarise_group(df, "band")
    category_table = summarise_group(df, "category")
    cluster_table = summarise_group(df, "cluster")

    b1 = cell_table.index[0]
    b2 = cell_table.index[1]
    b3 = cell_table.index[2]
    b4 = cell_table.index[3]
    top3 = {b1, b2, b3}

    in_top3 = df["cell"].isin(top3)
    a_test1 = df.loc[~in_top3, "delivery_min"]
    b_test1 = df.loc[in_top3, "delivery_min"]
    t1_mean_a, t1_mean_b, t1_t, t1_df, t1_p = welch_test(a_test1, b_test1)

    a_test2 = df.loc[df["cluster"] == "Thane", "delivery_min"]
    b_test2 = df.loc[df["cluster"] == "Powai", "delivery_min"]
    t2_mean_a, t2_mean_b, t2_t, t2_df, t2_p = welch_test(a_test2, b_test2)

    results = {
        "cells_with_150_or_more": int(len(cell_table)),
        "bottleneck_1": b1,
        "bottleneck_1_on_time_pct": float(cell_table.loc[b1, "on_time_pct"]),
        "bottleneck_2": b2,
        "bottleneck_2_on_time_pct": float(cell_table.loc[b2, "on_time_pct"]),
        "bottleneck_3": b3,
        "bottleneck_3_on_time_pct": float(cell_table.loc[b3, "on_time_pct"]),
        "fourth_lowest_cell": b4,
        "fourth_lowest_on_time_pct": float(cell_table.loc[b4, "on_time_pct"]),
        "lowest_band": band_table.index[0],
        "lowest_band_on_time_pct": float(band_table.iloc[0]["on_time_pct"]),
        "lowest_category": category_table.index[0],
        "lowest_category_on_time_pct": float(category_table.iloc[0]["on_time_pct"]),
        "lowest_cluster": cluster_table.index[0],
        "lowest_cluster_on_time_pct": float(cluster_table.iloc[0]["on_time_pct"]),
        "bottleneck_orders": int(in_top3.sum()),
        "test1_mean_a": float(t1_mean_a),
        "test1_mean_b": float(t1_mean_b),
        "test1_t": float(t1_t),
        "test1_df": float(t1_df),
        "test1_p_one_tail": float(t1_p),
        "test1_reject_h0": bool(t1_p < 0.05),
        "test2_mean_a": float(t2_mean_a),
        "test2_mean_b": float(t2_mean_b),
        "test2_t": float(t2_t),
        "test2_df": float(t2_df),
        "test2_p_one_tail": float(t2_p),
        "test2_reject_h0": bool(t2_p < 0.05),
    }

    return results, cell_table, band_table, category_table, cluster_table


def write_outputs(results, cell_table, band_table, category_table, cluster_table):
    os.makedirs("outputs", exist_ok=True)
    cell_table.to_csv("outputs/part_b_cell_table.csv", index_label="cell", float_format="%.4f")
    band_table.to_csv("outputs/part_b_band_table.csv", index_label="band", float_format="%.4f")
    category_table.to_csv("outputs/part_b_category_table.csv", index_label="category", float_format="%.4f")
    cluster_table.to_csv("outputs/part_b_cluster_table.csv", index_label="cluster", float_format="%.4f")

    ordered_keys = [
        "cells_with_150_or_more",
        "bottleneck_1",
        "bottleneck_1_on_time_pct",
        "bottleneck_2",
        "bottleneck_2_on_time_pct",
        "bottleneck_3",
        "bottleneck_3_on_time_pct",
        "fourth_lowest_cell",
        "fourth_lowest_on_time_pct",
        "lowest_band",
        "lowest_band_on_time_pct",
        "lowest_category",
        "lowest_category_on_time_pct",
        "lowest_cluster",
        "lowest_cluster_on_time_pct",
        "bottleneck_orders",
        "test1_mean_a",
        "test1_mean_b",
        "test1_t",
        "test1_df",
        "test1_p_one_tail",
        "test1_reject_h0",
        "test2_mean_a",
        "test2_mean_b",
        "test2_t",
        "test2_df",
        "test2_p_one_tail",
        "test2_reject_h0",
    ]
    with open("outputs/part_b_results.txt", "w", encoding="utf-8") as f:
        for k in ordered_keys:
            f.write(f"{k}\t{fmt(results[k])}\n")


if __name__ == "__main__":
    clean_df, _, _ = run_part_a()
    results, cell_table, band_table, category_table, cluster_table = run_part_b(clean_df)
    write_outputs(results, cell_table, band_table, category_table, cluster_table)