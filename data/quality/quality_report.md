# Data quality

Latest check: 2026-12-22

| Source | Check | Status | Value | Expected | Detail |
|---|---|---|---|---|---|
| eurostat | data_present | pass | 1318 | >0 |  |
| eurostat | series_present | pass | 6 | 6 |  |
| eurostat | row_count | pass | 1318 | >=1318 |  |
| eurostat | missing_months | pass | 0 | 0 |  |
| eurostat | invalid_values | pass | 0 | 0 |  |
| eurostat | latest_period | pass | 1 | <=2 months old | newest month is 2026-11 |
| eurostat | latest_change | pass | 0.095 | <0.4 | largest latest-month move, CP07332 I25 |
| google_flights | data_present | pass | 94 | >0 |  |
| google_flights | columns | pass |  |  |  |
| google_flights | invalid_rows | pass | 0 | 0 |  |
| google_flights | coverage | pass | 1.0 | >=0.95 | 94 of 94 found |
| google_flights | duplicates | pass | 0 | 0 |  |
| google_flights | price_range | pass | 0 | 0 | min 59, max 892; allowed 10 to 10000 |
| google_flights | row_count | pass | 94 | within 20% of 93.5 | +0.5% against the trailing median |
| google_flights | median_price | pass | 113.0 | within 25% of 115.25 | -2.0% against the trailing median |
| google_flights | snapshot_gap | warn | 2 | 0 | last snapshot 2026-12-19 |
| ryanair | data_present | pass | 3827 | >0 |  |
| ryanair | columns | pass |  |  |  |
| ryanair | invalid_rows | pass | 0 | 0 |  |
| ryanair | coverage | pass | 0.99 | >=0.95 | 97 of 98 found; missing PAD-6 |
| ryanair | duplicates | pass | 0 | 0 |  |
| ryanair | price_range | pass | 0 | 0 | min 14.99, max 499.99; allowed 1 to 1000 |
| ryanair | row_count | pass | 3827 | within 20% of 4070.5 | -6.0% against the trailing median |
| ryanair | median_price | pass | 50.93 | within 25% of 66.155 | -23.0% against the trailing median |
| ryanair | snapshot_gap | pass | 0 | 0 |  |
| wizzair | data_present | pass | 2541 | >0 |  |
| wizzair | columns | pass |  |  |  |
| wizzair | invalid_rows | pass | 0 | 0 |  |
| wizzair | coverage | pass | 1.0 | >=0.85 | 70 of 70 found |
| wizzair | duplicates | pass | 0 | 0 |  |
| wizzair | price_range | pass | 0 | 0 | min 20.89, max 234.99; allowed 5 to 1000 |
| wizzair | row_count | pass | 2541 | within 20% of 2445 | +3.9% against the trailing median |
| wizzair | median_price | pass | 40.44 | within 25% of 49.99 | -19.1% against the trailing median |
| wizzair | snapshot_gap | pass | 0 | 0 |  |

## Last 30 days

Each cell is the worst result that day, with warning and failure counts.

| Date | eurostat | google_flights | ryanair | wizzair |
|---|---|---|---|---|
| 2026-12-22 | pass | fail (1 warn, 4 fail) | pass | pass |
| 2026-12-21 | pass | fail (0 warn, 6 fail) | pass | pass |
| 2026-12-20 | pass | fail (0 warn, 4 fail) | pass | pass |
| 2026-12-19 | pass | fail (1 warn, 6 fail) | pass | pass |
| 2026-12-18 | pass | fail (0 warn, 6 fail) | pass | pass |
| 2026-12-17 | pass | fail (0 warn, 4 fail) | pass | pass |
| 2026-12-16 | pass | fail (0 warn, 4 fail) | warn (2 warn, 0 fail) | warn (2 warn, 0 fail) |
| 2026-12-15 | not checked | pass | not checked | not checked |
| 2026-12-14 | pass | pass | pass | pass |
| 2026-12-13 | pass | fail (0 warn, 2 fail) | pass | pass |
| 2026-12-12 | pass | pass | pass | pass |
| 2026-12-11 | pass | fail (0 warn, 2 fail) | pass | pass |
| 2026-12-10 | pass | pass | pass | pass |
| 2026-12-09 | pass | pass | pass | pass |
| 2026-12-08 | pass | pass | pass | pass |
| 2026-12-07 | pass | pass | pass | pass |
| 2026-12-06 | pass | pass | pass | pass |
| 2026-12-05 | pass | pass | pass | pass |
| 2026-12-04 | pass | pass | pass | pass |
| 2026-12-03 | pass | warn (1 warn, 0 fail) | warn (1 warn, 0 fail) | warn (1 warn, 0 fail) |
| 2026-12-02 | not checked | fail (0 warn, 2 fail) | not checked | not checked |
| 2026-12-01 | pass | fail (0 warn, 2 fail) | pass | pass |
| 2026-11-30 | pass | pass | pass | pass |
| 2026-11-29 | pass | fail (0 warn, 2 fail) | pass | pass |
| 2026-11-28 | pass | pass | pass | pass |
| 2026-11-27 | pass | pass | pass | pass |
| 2026-11-26 | pass | pass | pass | pass |
| 2026-11-25 | pass | pass | pass | pass |
| 2026-11-24 | pass | pass | pass | pass |
| 2026-11-23 | pass | pass | pass | pass |
