# Grounding Pack — Blinkit Delivery SLA Diagnostic

## Grounding Data (Facts the Assistant Must Treat as True)

1. `raw_rows` = 9060 (`outputs/part_a_results.txt`)
2. `duplicate_rows` = 60 (`outputs/part_a_results.txt`)
3. `blank_delivery_min` = 266 (`outputs/part_a_results.txt`)
4. `rows_clean` = 8734 across 28 distinct order dates — 4349 Mumbai and 4385 Bengaluru (`outputs/part_a_results.txt`)
5. `on_time_pct` (`delivery_min <= 10`) = 77.9025% (`outputs/part_a_results.txt`)
6. `on_time_pct_strict` (`delivery_min < 10`) = 65.0905% (`outputs/part_a_results.txt`)
7. `mean_delivery_min` = 8.7362 min and `median_delivery_min` = 9.0000 min (`outputs/part_a_results.txt`)
8. Top three bottleneck cells: `Andheri | Evening` = 8.2627%, `Koramangala | Evening` = 30.5785%, `Whitefield | Lunch` = 51.4986%; fourth-lowest cell `Powai | Evening` = 70.1717%; `bottleneck_orders` = 1323 (`outputs/part_b_results.txt`)
9. Lowest single dimensions: band `Evening` = 54.2256%, category `Fruits & Vegetables` = 62.8239%, cluster `Andheri` = 64.9351% (`outputs/part_b_results.txt`)
10. Hypothesis tests at `alpha = 0.05`: Test 1 (bottleneck vs. rest) `mean_a = 8.1374`, `mean_b = 12.0907`, `t = -52.8482`, `p_one_tail = 0.0000`, `reject_h0 = yes`; Test 2 (Thane vs. Powai) `mean_a = 8.2602`, `mean_b = 8.3104`, `t = -0.6139`, `p_one_tail = 0.2697`, `reject_h0 = no` (`outputs/part_b_results.txt`)
11. Final OLS model (`n = 8734`, `R^2 = 0.6790`): `coef_intercept = 2.4396`, `coef_items = 0.3472`, `coef_distance_km = 2.0674`, `coef_evening_peak = 2.5454`, `coef_fruits_veg = 1.5656`; multicollinearity check `corr_riders_evening_peak = -0.9607` (`outputs/part_c_results.txt`)
12. Fix ranking by raw minutes saved: `fix_rank_1 = shorter_radius_0_5km` (9028.5037 min), `fix_rank_2 = evening_peak_capacity` (7017.7456 min), `fix_rank_3 = fruits_veg_picking` (2960.5123 min); flagged cluster (`mean residual > 0.5` min): `Andheri` at 0.9345 min (`outputs/part_c_results.txt`)

## Decision Guidelines

1. Never rank or recommend fixes on a single number alone; pair raw minutes saved with Part B bottleneck severity, statistical test limits, and operational feasibility.
2. Treat a difference as statistically notable at `alpha = 0.05` only when `p_one_tail < 0.05`, while noting post-hoc selection bias on Test 1 and that failing to reject `H0` in Test 2 does not prove equality.
3. Exclude collinear ratio predictors (`riders_per_open_order`, correlation `-0.9607` with `evening_peak`) from the final causal/sizing model because they duplicate demand regimes and distort coefficient signs.
4. Always write the SLA rule explicitly as `<= 10` (`on_time_pct`) or `< 10` (`on_time_pct_strict`) because boundary orders shift the rate by 12.8120 percentage points.
5. Require a randomised A/B test before scaling any operational fix, and label unmodeled cluster residuals (`Andheri` at 0.9345 min) as `cause unknown`.
```[cite: 27, 28, 29]