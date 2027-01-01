# Blinkit Delivery SLA Diagnostic

Decision Pack diagnosing where Blinkit's 10-minute delivery SLA breaks in Mumbai and Bengaluru, testing whether bottlenecks are statistically real, sizing candidate operational fixes, and governing an AI-assisted insight assistant.

## Run Order (From Repository Root)

Run all commands from the repository root (blinkit-sla-diagnostic/), not from inside code/:

1. python generate_data.py
2. python code/part_a.py
3. python code/part_b.py
4. python code/part_c.py
## Raw Data Fingerprint

From outputs/fingerprint.txt:

- orders_raw.csv rows = 9060
- sum of items = 37016
- sum of store_id = 59229

## Part A Cleaning Rules & Rationale

- Exact duplicates: Dropped with drop_exact_duplicates (keeping first occurrence) so repeated exports do not double-count orders.
- Blank delivery_min: Dropped with dropna() after defect counting because missing outcomes cannot be imputed reliably for SLA diagnosis.
- Impossible delivery_min (> 90): Replaced with the median of valid delivery_min values (computed on the deduplicated table before any replacement) to prevent typing errors from skewing means.
- Impossible distance_km (> 10): Replaced with the median of valid distance_km values (computed on the deduplicated table before any replacement) to remove obvious entry mistakes.
- Cluster and category text: Standardised with plain mapping functions to fixed canonical labels so spelling variants do not split groups.

## AI Assistant Disclosure

An AI assistant helped draft the initial structure of code/part_a.py, code/part_b.py, code/part_c.py, and starter Markdown drafts; all outputs were generated locally by running the scripts and verified against the committed outputs/ files.