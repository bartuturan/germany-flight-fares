# Data quality

Latest check: 2026-12-31

| Source | Check | Status | Value | Expected | Detail |
|---|---|---|---|---|---|
| eurostat | data_present | pass | 1318 | >0 |  |
| eurostat | series_present | pass | 6 | 6 |  |
| eurostat | row_count | pass | 1318 | >=1318 |  |
| eurostat | missing_months | pass | 0 | 0 |  |
| eurostat | invalid_values | pass | 0 | 0 |  |
| eurostat | latest_period | pass | 1 | <=2 months old | newest month is 2026-11 |
| eurostat | latest_change | pass | 0.095 | <0.4 | largest latest-month move, CP07332 I25 |
| google_flights | scrape | fail |  |  | 5 Google searches failed in a row and none has worked |
| google_flights | data_present | fail | 0 | >0 | no fares for this date |
| ryanair | data_present | pass | 3859 | >0 |  |
| ryanair | columns | pass |  |  |  |
| ryanair | invalid_rows | pass | 0 | 0 |  |
| ryanair | coverage | pass | 1.0 | >=0.95 | 98 of 98 found |
| ryanair | duplicates | pass | 0 | 0 |  |
| ryanair | price_range | pass | 0 | 0 | min 14.99, max 426.99; allowed 1 to 1000 |
| ryanair | row_count | pass | 3859 | within 20% of 3846 | +0.3% against the trailing median |
| ryanair | median_price | pass | 50.63 | within 25% of 49.66 | +2.0% against the trailing median |
| ryanair | snapshot_gap | pass | 0 | 0 |  |
| wizzair | data_present | pass | 2623 | >0 |  |
| wizzair | columns | pass |  |  |  |
| wizzair | invalid_rows | pass | 0 | 0 |  |
| wizzair | coverage | pass | 1.0 | >=0.85 | 70 of 70 found |
| wizzair | duplicates | pass | 0 | 0 |  |
| wizzair | price_range | pass | 0 | 0 | min 13.43, max 179.99; allowed 5 to 1000 |
| wizzair | row_count | pass | 2623 | within 20% of 2591.5 | +1.2% against the trailing median |
| wizzair | median_price | pass | 35.99 | within 25% of 39.99 | -10.0% against the trailing median |
| wizzair | snapshot_gap | pass | 0 | 0 |  |

## Last 30 days

Each cell is the worst result that day, with warning and failure counts.

| Date | eurostat | google_flights | ryanair | wizzair |
|---|---|---|---|---|
| 2026-12-31 | pass | fail (0 warn, 6 fail) | pass | pass |
| 2026-12-30 | pass | fail (0 warn, 6 fail) | pass | pass |
| 2026-12-29 | pass | fail (0 warn, 6 fail) | pass | pass |
| 2026-12-28 | pass | fail (0 warn, 6 fail) | pass | pass |
| 2026-12-27 | pass | fail (0 warn, 6 fail) | pass | pass |
| 2026-12-26 | pass | fail (1 warn, 4 fail) | pass | pass |
| 2026-12-25 | pass | fail (0 warn, 6 fail) | pass | pass |
| 2026-12-24 | pass | fail (0 warn, 4 fail) | pass | pass |
| 2026-12-23 | pass | fail (0 warn, 4 fail) | pass | pass |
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
