# Verification Log — Guided Run (`agent/run_1.md`)

## Claim Checks (Against Committed Outputs)

| # | Claim in `agent/run_1.md` | Checked File & Value | Verdict |
| --- | --- | --- | --- |
| 1 | 9,060 raw rows, 60 duplicates, 266 blanks, 8,734 clean rows (4,349 Mumbai, 4,385 Bengaluru) | `outputs/part_a_results.txt`: `raw_rows=9060`, `duplicate_rows=60`, `blank_delivery_min=266`, `rows_clean=8734`, `orders_mumbai=4349`, `orders_bengaluru=4385` | supported |
| 2 | `on_time_pct` (`<= 10`) = 77.9025% and `on_time_pct_strict` (`< 10`) = 65.0905% (12.8120 pp shift) | `outputs/part_a_results.txt`: `on_time_pct=77.9025`, `on_time_pct_strict=65.0905` | supported |
| 3 | Top bottlenecks: `Andheri \| Evening` 8.2627%, `Koramangala \| Evening` 30.5785%, `Whitefield \| Lunch` 51.4986%, `Powai \| Evening` 70.1717% (`bottleneck_orders = 1,323`) | `outputs/part_b_results.txt`: matches all four cell values and `bottleneck_orders=1323` | supported |
| 4 | Final OLS `R^2 = 0.6790`, `corr_riders_evening_peak = -0.9607`, and `Andheri` mean residual = `0.9345` min | `outputs/part_c_results.txt`: `model_r2=0.6790`, `corr_riders_evening_peak=-0.9607`, `top_residual_cluster=Andheri`, `top_residual_cluster_mean=0.9345` | supported |
| 5 | `shorter_radius_0_5km` addresses high-severity cells in `Andheri`, `Koramangala`, and `Whitefield` | `outputs/part_c_results.txt` & `outputs/part_b_results.txt`: OLS model has no cluster terms, and `Andheri` keeps a `0.9345` min residual | unsupported |

## Defects Found Across Both Runs

1. **External and unverified claims in baseline (`agent/baseline_run.md`):** The ungrounded reply cites outside store counts, festive strike dates, Bernstein percentages, and student GitHub projects not present in the project data.
2. **Over-claimed cell attribution in guided run (`agent/run_1.md`):** Linking `shorter_radius_0_5km` directly to specific bottleneck cells (`Andheri`, `Koramangala`, `Whitefield`) stretches beyond what the non-cluster OLS model supports.

## Baseline vs. Guided Comparison

The grounding pack replaced external speculation and unverified industry metrics with exact, reproducible figures from `outputs/part_a_results.txt`, `outputs/part_b_results.txt`, and `outputs/part_c_results.txt`. It also enforced explicit SLA boundary notation (`<= 10` vs. `< 10`), statistical test caveats, multicollinearity discipline, and `"cause unknown"` framing for the `Andheri` residual. It did not eliminate minor over-extension in mapping fixes directly to cluster-level bottleneck cells, nor did it supply store-level INR cost data.