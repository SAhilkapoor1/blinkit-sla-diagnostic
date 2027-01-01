# Data Dictionary — Blinkit Delivery SLA Diagnostic

Raw dataset: `data/orders_raw.csv` (10 columns; four weeks: 5 October to 1 November 2026).

| table | column | meaning | unit or allowed values | owning team | data-quality risk |
| --- | --- | --- | --- | --- | --- |
| orders_raw.csv | order_id | Unique order number | Integer (1 to 9000) | Order Management Engineering | Exact duplicate rows planted: 60 duplicate rows removed during deduplication (from `outputs/part_a_results.txt`). |
| orders_raw.csv | store_id | Dark store that served the order | Integer store ID (1 to 12) | Dark Store Operations | Store-to-cluster mapping errors or inactive store IDs could misattribute delays to the wrong dark store. |
| orders_raw.csv | cluster | Dark-store cluster name | Text (6 canonical clusters: Andheri, Powai, Thane, Koramangala, Whitefield, HSR Layout) | Regional Operations | Inconsistent spellings/casing planted: 17 distinct non-blank spellings before cleaning (standardised to 6). |
| orders_raw.csv | city | City where the order was placed | Text (`Mumbai` or `Bengaluru`) | Regional Operations | A mislabelled city would distort city-level SLA comparisons (4349 Mumbai vs 4385 Bengaluru clean orders). |
| orders_raw.csv | category | Product category of the order | Text (5 canonical categories) | Catalog & Merchandising | Inconsistent spellings/casing planted: 10 distinct non-blank spellings before cleaning (standardised to 5). |
| orders_raw.csv | order_ts | Order placement timestamp | Text `YYYY-MM-DD HH:MM:SS` | Order Management Engineering | Wrong timezone or malformed timestamp text would break `order_date`, `order_hour`, and peak `band` classification. |
| orders_raw.csv | items | Number of items in the order | Positive integer (item count) | Dark Store Picking Ops | Extreme basket sizes or zero/negative counts would distort picking-time estimates in regression. |
| orders_raw.csv | distance_km | Distance from dark store to customer | Decimal in km (valid: `<= 10` km) | Routing & Last-Mile Ops | Impossible values (`> 10` km) planted: 42 rows replaced with median valid distance (1.8000 km). |
| orders_raw.csv | riders_per_open_order | Riders online per open order when order was placed | Positive decimal ratio | Fleet Staffing Ops | Endogenous ratio strongly correlated with `evening_peak`; keeping it in OLS causes multicollinearity and misleading signs. |
| orders_raw.csv | delivery_min | Minutes from order to delivery | Numeric minutes (valid: `<= 90` min) | Last-Mile Delivery Ops | Blank delivery times planted: 266 rows dropped; impossible values (`> 90` min) planted: 23 rows replaced with median valid delivery (9.0000 min). |