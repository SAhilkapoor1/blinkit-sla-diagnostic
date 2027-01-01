# Chart Specification — Blinkit Delivery SLA Diagnostic

This document specifies three textual charts (no images or screenshots committed) that carry the SLA diagnostic and prioritisation decision for Mumbai and Bengaluru.

---

## Chart 1: On-Time Delivery Rate by Dark-Store Cluster

- **Question answered:** Which dark-store clusters miss the 10-minute delivery promise most often?
- **Chart type and rule:** Horizontal bar chart — justified by the **comparison** rule (comparing a single metric across six discrete categories, sorted ascending so the worst cluster sits at the top).
- **Axes and units:** X-axis: `on_time_pct` (percentage of clean orders with `delivery_min <= 10`, unit: `%`). Y-axis: `cluster` (6 canonical dark-store clusters, text labels).
- **Baseline:** Zero (`0%`) on the X-axis. Starting at zero prevents exaggerating differences between clusters; a truncated baseline would produce a lie factor above 1 and distort the visual gap between the worst and best clusters.
- **Colour use:** Single sequential hue (blue saturation scale) or neutral slate grey with one colour-blind-safe accent (muted vermilion/orange) strictly for `Andheri` (lowest cluster at 64.9351%); no rainbow palette.
- **Table of values (copied from `outputs/part_b_cluster_table.csv`):**

| cluster | orders | on_time_pct | mean_delivery_min |
| --- | --- | --- | --- |
| Andheri | 1463 | 64.9351 | 9.6446 |
| Koramangala | 1482 | 71.8623 | 9.0607 |
| Whitefield | 1447 | 76.5722 | 8.8487 |
| Powai | 1437 | 84.2032 | 8.3104 |
| HSR Layout | 1456 | 85.0275 | 8.2754 |
| Thane | 1449 | 85.0932 | 8.2602 |

---

## Chart 2: On-Time Delivery Rate by Time Band

- **Question answered:** At which hours of the day does the 10-minute delivery promise degrade most severely?
- **Chart type and rule:** Vertical column chart — justified by the **comparison** rule (comparing ordered time bands from Morning through Evening to expose peak-hour degradation).
- **Axes and units:** X-axis: `band` (`Morning` 6–10, `Lunch` 11–14, `Afternoon` 15–18, `Evening` 19–22). Y-axis: `on_time_pct` (unit: `%`).
- **Baseline:** Zero (`0%`) on the Y-axis. A non-zero baseline would visually inflate the `Evening` drop (54.2256%) relative to other bands (lie factor > 1).
- **Colour use:** Ordered saturation along a single colour-blind-friendly sequential palette (light to dark teal/blue) mapping magnitude of `mean_delivery_min` (darker = slower), no rainbow.
- **Table of values (copied from `outputs/part_b_band_table.csv`):**

| band | orders | on_time_pct | mean_delivery_min |
| --- | --- | --- | --- |
| Evening | 2757 | 54.2256 | 10.4918 |
| Lunch | 2272 | 84.6391 | 8.2606 |
| Morning | 1914 | 91.2226 | 7.7476 |
| Afternoon | 1791 | 91.5690 | 7.6935 |

---

## Chart 3: Mean Delivery-Time Residual by Cluster (What the Model Misses)

- **Question answered:** After accounting for items, distance, evening peak, and fresh produce, which clusters still run slower than predicted?
- **Chart type and rule:** Diverging horizontal bar chart — justified by the **distribution / comparison** rule (showing signed deviations around zero minutes and flagging `Andheri` at 0.9345 minutes above `+0.5`).
- **Axes and units:** X-axis: mean residual (`delivery_min - predicted_delivery_min`, unit: `minutes`). Y-axis: `cluster` (6 clusters, sorted descending).
- **Baseline:** Zero (`0.0000` minutes) is the structural reference line representing exact model prediction. Moving the baseline away from zero would misclassify positive and negative residuals and distort which clusters cross the `+0.5`-minute flag threshold (lie factor > 1).
- **Colour use:** Diverging colour-blind-safe palette (muted orange/vermilion for positive residuals `> +0.5` min, light grey for `-0.5` to `+0.5` min, muted blue for negative residuals `< -0.5` min); hue encodes direction, saturation encodes magnitude. No rainbow.
- **Table of values (copied from `outputs/part_c_residual_by_cluster.csv`):**

| cluster | residual |
| --- | --- |
| Andheri | 0.9345 |
| Koramangala | 0.3145 |
| Whitefield | 0.1895 |
| Powai | -0.4657 |
| HSR Layout | -0.4916 |
| Thane | -0.4986 |

---

## Dashboard Layout and Interactivity

The three charts sit on a single **tiled** (non-floating) one-page executive layout so nothing overlaps across screen sizes: Chart 1 (Cluster SLA) occupies the top-left panel, Chart 2 (Time-Band SLA) occupies the top-right panel, and Chart 3 (Cluster Residuals) spans the bottom row across full width. Chart 1 acts as the primary cross-filter for the dashboard—selecting a cluster filters Chart 2 to show that cluster's time-band SLA profile and highlights the corresponding row in Chart 3. The reader also receives a single city dropdown filter (`All`, `Mumbai`, `Bengaluru`) at the top header to slice all three panels without cluttering the canvas.