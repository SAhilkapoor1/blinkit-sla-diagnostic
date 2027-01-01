import sys

sys.path.insert(0, ".")

import os
import pandas as pd
from helpers import fmt, ols_report
from part_a import run_part_a

CANDIDATE_PREDICTORS = [
    "items",
    "distance_km",
    "evening_peak",
    "fruits_veg",
    "riders_per_open_order",
]
FINAL_PREDICTORS = ["items", "distance_km", "evening_peak", "fruits_veg"]


def run_part_c(clean_df, part_a_results):
    df = clean_df.copy()

    corr = df[CANDIDATE_PREDICTORS].corr()
    corr_riders_evening_peak = float(corr.loc["riders_per_open_order", "evening_peak"])
    corr_items_distance = float(corr.loc["items", "distance_km"])

    full_table, full_r2, _ = ols_report(df[CANDIDATE_PREDICTORS], df["delivery_min"])
    full_coef_evening_peak = float(full_table.loc["evening_peak", "coef"])
    full_coef_riders = float(full_table.loc["riders_per_open_order", "coef"])

    final_table, final_r2, model_n = ols_report(df[FINAL_PREDICTORS], df["delivery_min"])
    reg_out = final_table.loc[["intercept"] + FINAL_PREDICTORS, ["coef", "std_err", "t", "p_value"]].copy()
    reg_out.index.name = "term"

    coef_intercept = float(reg_out.loc["intercept", "coef"])
    coef_items = float(reg_out.loc["items", "coef"])
    coef_distance_km = float(reg_out.loc["distance_km", "coef"])
    coef_evening_peak = float(reg_out.loc["evening_peak", "coef"])
    coef_fruits_veg = float(reg_out.loc["fruits_veg", "coef"])

    fixes = [
        (
            "evening_peak_capacity",
            float(coef_evening_peak * part_a_results["evening_peak_orders"]),
        ),
        (
            "fruits_veg_picking",
            float(coef_fruits_veg * part_a_results["fruits_veg_orders"]),
        ),
        (
            "shorter_radius_0_5km",
            float(coef_distance_km * 0.5 * model_n),
        ),
    ]
    fixes_sorted = sorted(fixes, key=lambda x: x[1], reverse=True)

    def predict_row(row):
        return (
            coef_intercept
            + coef_items * row["items"]
            + coef_distance_km * row["distance_km"]
            + coef_evening_peak * row["evening_peak"]
            + coef_fruits_veg * row["fruits_veg"]
        )

    df["pred_delivery_min"] = df.apply(predict_row, axis=1)
    df["residual"] = df["delivery_min"] - df["pred_delivery_min"]

    resid_by_cluster = (
        df.groupby("cluster")["residual"]
        .mean()
        .reset_index()
        .rename(columns={"residual": "residual"})
        .sort_values(by="residual", ascending=False)
    )

    flagged = sorted(
        resid_by_cluster.loc[resid_by_cluster["residual"] > 0.5, "cluster"].tolist()
    )
    flagged_str = "; ".join(flagged) if flagged else "none"

    top_cluster = str(resid_by_cluster.iloc[0]["cluster"])
    top_cluster_mean = float(resid_by_cluster.iloc[0]["residual"])

    results = {
        "corr_riders_evening_peak": corr_riders_evening_peak,
        "corr_items_distance": corr_items_distance,
        "full_model_r2": float(full_r2),
        "full_model_coef_evening_peak": full_coef_evening_peak,
        "full_model_coef_riders": full_coef_riders,
        "model_n": int(model_n),
        "model_r2": float(final_r2),
        "coef_intercept": coef_intercept,
        "p_intercept": float(reg_out.loc["intercept", "p_value"]),
        "coef_items": coef_items,
        "p_items": float(reg_out.loc["items", "p_value"]),
        "coef_distance_km": coef_distance_km,
        "p_distance_km": float(reg_out.loc["distance_km", "p_value"]),
        "coef_evening_peak": coef_evening_peak,
        "p_evening_peak": float(reg_out.loc["evening_peak", "p_value"]),
        "coef_fruits_veg": coef_fruits_veg,
        "p_fruits_veg": float(reg_out.loc["fruits_veg", "p_value"]),
        "fix_rank_1": fixes_sorted[0][0],
        "fix_rank_1_minutes_saved": fixes_sorted[0][1],
        "fix_rank_2": fixes_sorted[1][0],
        "fix_rank_2_minutes_saved": fixes_sorted[1][1],
        "fix_rank_3": fixes_sorted[2][0],
        "fix_rank_3_minutes_saved": fixes_sorted[2][1],
        "clusters_flagged_residual_gt_0_5": flagged_str,
        "top_residual_cluster": top_cluster,
        "top_residual_cluster_mean": top_cluster_mean,
    }
    return results, reg_out, resid_by_cluster


def write_outputs(results, reg_out, resid_by_cluster):
    os.makedirs("outputs", exist_ok=True)
    reg_out.to_csv("outputs/part_c_regression.csv", index_label="term", float_format="%.4f")
    resid_by_cluster.to_csv(
        "outputs/part_c_residual_by_cluster.csv", index=False, float_format="%.4f"
    )

    ordered_keys = [
        "corr_riders_evening_peak",
        "corr_items_distance",
        "full_model_r2",
        "full_model_coef_evening_peak",
        "full_model_coef_riders",
        "model_n",
        "model_r2",
        "coef_intercept",
        "p_intercept",
        "coef_items",
        "p_items",
        "coef_distance_km",
        "p_distance_km",
        "coef_evening_peak",
        "p_evening_peak",
        "coef_fruits_veg",
        "p_fruits_veg",
        "fix_rank_1",
        "fix_rank_1_minutes_saved",
        "fix_rank_2",
        "fix_rank_2_minutes_saved",
        "fix_rank_3",
        "fix_rank_3_minutes_saved",
        "clusters_flagged_residual_gt_0_5",
        "top_residual_cluster",
        "top_residual_cluster_mean",
    ]
    with open("outputs/part_c_results.txt", "w", encoding="utf-8") as f:
        for k in ordered_keys:
            f.write(f"{k}\t{fmt(results[k])}\n")


if __name__ == "__main__":
    clean_df, part_a_results, _ = run_part_a()
    results, reg_out, resid_by_cluster = run_part_c(clean_df, part_a_results)
    write_outputs(results, reg_out, resid_by_cluster)