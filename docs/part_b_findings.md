# Part B Findings — Blinkit Delivery SLA Diagnostic

## (a) Top Three Bottleneck Cells and Gap to Fourth-Lowest
The three worst-performing `cluster | band` cells are `Andheri | Evening` (8.2627% on time), `Koramangala | Evening` (30.5785% on time), and `Whitefield | Lunch` (51.4986% on time), covering 1323 clean orders out of 8734. The fourth-lowest cell is `Powai | Evening` at 70.1717% on time, so the gap from the third-worst bottleneck is 70.1717 - 51.4986 = 18.6731 percentage points (and 61.9090 percentage points above `Andheri | Evening`).

## (b) Lowest Band, Category, and Cluster
Across single-dimension summaries, the lowest band is `Evening` (54.2256%), the lowest category is `Fruits & Vegetables` (62.8239%), and the lowest cluster is `Andheri` (64.9351%). A cluster-level average alone hides a pattern because peak-hour queues or category mixes inside a cluster can pull specific cells far below the cluster mean while quieter hours mask the drop.

## (c) SLA Boundary Note (`<= 10` vs. `< 10`)
On the cleaned orders, `on_time_pct` (`delivery_min <= 10`) is 77.9025% whereas `on_time_pct_strict` (`delivery_min < 10`) is 65.0905%, a difference of 12.8120 percentage points. "Within 10 minutes" must always be written explicitly as `<= 10` or `< 10` because orders landing exactly on 10 minutes shift the pass rate by more than twelve points.

## (d) Test 1 — Bottleneck Cells vs. The Rest
- Hypotheses (`alpha = 0.05`, one-tailed Welch test): `H0: mean(a) >= mean(b)` versus `H1: mean(a) < mean(b)`, where `a` is `delivery_min` outside the three bottleneck cells and `b` is `delivery_min` inside them.
- Results: `mean_a = 8.1374`, `mean_b = 12.0907`, `t = -52.8482`, `df = 1676.2445`, `p_one_tail = 0.0000`, `reject_h0 = yes`.
- Business meaning of Type I error: Concluding that the three bottleneck cells are genuinely slower than the rest when they are not, risking misallocated rider capacity and budget.
- Selection-bias caveat: Because the three cells were chosen after inspecting the data for the lowest `on_time_pct`, the `p`-value overstates the evidence relative to a pre-specified test.

## (e) Test 2 — Control Comparison (Thane vs. Powai)
- Hypotheses (`alpha = 0.05`, one-tailed Welch test): `H0: mean(Thane) >= mean(Powai)` versus `H1: mean(Thane) < mean(Powai)`.
- Results: `mean_a = 8.2602`, `mean_b = 8.3104`, `t = -0.6139`, `df = 2882.7790`, `p_one_tail = 0.2697`, `reject_h0 = no`.
- Interpretation & Type II error: Failing to reject `H0` is not proof that Thane and Powai have equal true delivery times, and a Type II error here would mean missing a real speed advantage in Thane over Powai.

## (f) Correlation vs. Causation
A cell-level bottleneck shows where the 10-minute promise breaks rather than why, because observational grouping reflects correlation rather than causation — for example, local traffic congestion or rider-shift shortages could act as a lurking variable.