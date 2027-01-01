# Part C Findings and Recommendations — Blinkit Delivery SLA Diagnostic

## (a) Prioritised Fixes (Minutes Saved and Justification)
1. **Priority 1 — `evening_peak_capacity`** (7017.7456 minutes saved over four weeks; addresses `Andheri | Evening` at 8.2627% and `Koramangala | Evening` at 30.5785% from Part B).
2. **Priority 2 — `shorter_radius_0_5km`** (9028.5037 minutes saved over four weeks; addresses distance-driven delivery time across all 8734 clean orders).
3. **Priority 3 — `fruits_veg_picking`** (2960.5123 minutes saved over four weeks; addresses `Fruits & Vegetables` at 62.8239% on-time delivery and `Whitefield | Lunch` picking friction).

- **Priority vs. pure minutes-saved ranking:** The recommended priority reorders `evening_peak_capacity` ahead of `shorter_radius_0_5km` (which ranks first by raw minutes saved: 9028.5037 vs. 7017.7456, a difference of 2010.7581 minutes) because evening-peak orders drive the most severe SLA collapse in `Andheri | Evening` and `Koramangala | Evening`, whereas shrinking delivery radius across dark stores is structurally harder in the short term.

## (b) Full Model vs. Final Model
- **Multicollinearity check:** `corr_riders_evening_peak = -0.9607`, `corr_items_distance = -0.0158`; full-model `R^2 = 0.6792` versus final-model `R^2 = 0.6790` on `n = 8734` orders (difference of -0.0002).
- **Reading `riders_per_open_order`:** In the full model, `coef_evening_peak = 2.7852` and `coef_riders = 0.2662`. A positive coefficient on `riders_per_open_order` reflects ratio endogeneity and severe collinearity with `evening_peak` (`-0.9607`) rather than a direct operational lever, so dropping it in the final model (`items`, `distance_km`, `evening_peak`, `fruits_veg`) is reasonable.

## (c) Residual Diagnostics and Model Limits
- **Flagged clusters (`mean residual > 0.5` min):** `Andheri`; highest residual cluster is `Andheri` at 0.9345 minutes (from `outputs/part_c_residual_by_cluster.csv`).
- **What the residuals show:** `Andheri` remaining above `+0.5` minutes shows that the four-predictor linear model (`R^2 = 0.6790`) cannot explain all cluster-level slowness, pointing to unmodeled store-specific queues, routing, or local conditions (`cause unknown` until tested).

## (d) Randomised A/B Test for Priority 1 and Caveat
- **Randomisation unit:** Dark-store evening shifts or eligible order slots (avoiding spillovers across adjacent orders where feasible).
- **Groups:** Control group receives current staffing/routing; test group receives `evening_peak_capacity` intervention.
- **Primary metric:** Mean `delivery_min` (with `on_time_pct` and `on_time_pct_strict` as guardrails).
- **Hypotheses & alpha:** `H0: mean_test >= mean_control` vs. `H1: mean_test < mean_control` at `alpha = 0.05`.
- **Caveat:** Because observational regression captures correlation rather than causation, estimated minutes saved may over- or under-state true lift if unmeasured demand shifts or confounding variables are present.