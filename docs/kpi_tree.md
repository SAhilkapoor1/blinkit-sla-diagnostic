# KPI Tree — Blinkit 10-Minute Delivery SLA

- **North Star — `on_time_pct`:** 77.9025% (orders delivered with `delivery_min <= 10`) — Owner: Regional Operations Director.
  - **Influencing Metric 1 — Evening Peak Share (`evening_peak_orders / rows_clean`):** 2757 / 8734 = 0.3157 (31.57%) — Owner: Fleet Staffing Lead. Higher evening-peak share drags `on_time_pct` down when rider queues build between 19:00 and 22:00.
  - **Influencing Metric 2 — Fruits & Vegetables Share (`fruits_veg_orders / rows_clean`):** 1891 / 8734 = 0.2165 (21.65%) — Owner: Dark Store Picking Lead. Slower picking on fresh produce adds handling minutes and lowers `on_time_pct`.
  - **Influencing Metric 3 — Mean Delivery Time (`mean_delivery_min`):** 8.7362 min — Owner: Last-Mile Delivery Lead. Lowering average delivery minutes directly lifts the share of orders finishing at or under 10 minutes.
  - **Influencing Metric 4 — Daily Clean Order Volume (`rows_clean / distinct_order_dates`):** 8734 / 28 = 311.9286 orders/day — Owner: Order Management Engineering. Spikes in daily volume can saturate store picking and rider capacity, reducing `on_time_pct`.

## Guardrails

| Guardrail | Formula / Source | Current Value | Owner | How Pushing `on_time_pct` Could Damage It |
| --- | --- | --- | --- | --- |
| `on_time_pct_strict` | `mean(on_time_strict) * 100` (`delivery_min < 10`) | 65.0905% | Quality & SLA Governance Lead | Teams can bunch deliveries right on the 10.0-minute boundary, lifting `on_time_pct` while leaving `< 10`-minute performance flat. |
| `median_delivery_min` | `median(delivery_min)` on clean rows | 9.0000 min | Last-Mile Delivery Lead | Prioritising easy short orders can lift `on_time_pct` while long-tail or high-variance deliveries worsen. |
| Blank delivery share | `blank_delivery_min / rows_after_dedupe` | 266 / 9000 = 0.0296 (2.96%) | Data Engineering Lead | Rushing status logging or dropping incomplete telemetry can hide late orders and artificially inflate reported `on_time_pct`. |

## Framing Note

This KPI tree is descriptive (it maps what happened in the four-week cleaned extract and who owns each metric), and Part C adds prescriptive sizing by estimating minutes saved and surfacing where the regression model leaves unexplained cluster residuals.