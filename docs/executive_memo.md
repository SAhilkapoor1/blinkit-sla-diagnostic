# Memorandum

**To:** Regional Operations Director, Blinkit  
**From:** Operations Analytics Team  
**Date:** `<YYYY-MM-DD>`  
**Subject:** Bengaluru and Mumbai 10-Minute SLA Diagnostic and First Three Fixes  

## Problem
City-wide reporting masks where Blinkit's 10-minute delivery promise is slipping across Mumbai and Bengaluru. Across 8,734 cleaned orders over four weeks, on-time delivery (`<= 10` minutes) stands at 77.9025% (strict `< 10` minutes: 65.0905%), requiring a disciplined choice of which three operational fixes to fund first[cite: 2, 13, 24, 26].

## Challenge
The raw order extract contains data defects—60 exact duplicates, 266 blank delivery times, 23 impossible delivery durations above 90 minutes, 42 impossible distances above 10 km, and spelling variants across clusters and categories—that distort uncleaned summaries[cite: 2, 13, 24, 26]. Statistically, post-hoc bottleneck testing overstates evidence, collinearity makes raw fleet ratios unreliable, and observational regression cannot prove causation (`cause unknown` for unmodeled cluster drivers)[cite: 18, 19, 24].

## Resolution
Prioritise funding in this order based on outputs from `outputs/part_c_results.txt`: (1) `<fix_rank_1>` (`<fix_rank_1_minutes_saved>` minutes saved), (2) `<fix_rank_2>` (`<fix_rank_2_minutes_saved>` minutes saved), and (3) `<fix_rank_3>` (`<fix_rank_3_minutes_saved>` minutes saved)[cite: 20, 21, 24]. Because our regression model leaves residual slowness in `<clusters_flagged_residual_gt_0_5>` (`cause unknown`), a caveat that could reverse this ranking is if a randomized pilot shows actual minute savings fall materially below model estimates or cost more per minute in INR than alternatives[cite: 20, 21, 24].

**Next step:** Launch a randomized A/B test on `<fix_rank_1>` before full rollout, owned by `<Owner Role>`, with readout due `<YYYY-MM-DD>`[cite: 22, 24].