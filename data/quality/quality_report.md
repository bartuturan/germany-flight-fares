# Data quality

Latest check: 2026-12-16

| Source | Check | Status | Value | Expected | Detail |
|---|---|---|---|---|---|
| eurostat | data_present | pass | 1312 | >0 |  |
| eurostat | series_present | pass | 6 | 6 |  |
| eurostat | row_count | pass | 1312 | >=1312 |  |
| eurostat | missing_months | pass | 0 | 0 |  |
| eurostat | invalid_values | pass | 0 | 0 |  |
| eurostat | latest_period | pass | 2 | <=2 months old | newest month is 2026-10 |
| eurostat | latest_change | pass | 0.133 | <0.4 | largest latest-month move, CP07332 I25 |
| google_flights | scrape | fail |  |  | 5 Google searches failed in a row and none has worked |
| google_flights | data_present | fail | 0 | >0 | no fares for this date |
| ryanair | data_present | pass | 4077 | >0 |  |
| ryanair | columns | pass |  |  |  |
| ryanair | invalid_rows | pass | 0 | 0 |  |
| ryanair | coverage | pass | 1.0 | >=0.95 | 98 of 98 found |
| ryanair | duplicates | pass | 0 | 0 |  |
| ryanair | price_range | pass | 0 | 0 | min 14.99, max 599.99; allowed 1 to 1000 |
| ryanair | row_count | pass | 4077 | within 20% of 4192.5 | -2.8% against the trailing median |
| ryanair | median_price | pass | 65.32 | within 25% of 75.23 | -13.2% against the trailing median |
| ryanair | snapshot_gap | warn | 1 | 0 | last snapshot 2026-12-14 |
| wizzair | data_present | pass | 2436 | >0 |  |
| wizzair | columns | pass |  |  |  |
| wizzair | invalid_rows | pass | 0 | 0 |  |
| wizzair | coverage | pass | 0.986 | >=0.85 | 69 of 70 found; missing FDH-0 |
| wizzair | duplicates | pass | 0 | 0 |  |
| wizzair | price_range | pass | 0 | 0 | min 17.79, max 374.99; allowed 5 to 1000 |
| wizzair | row_count | pass | 2436 | within 20% of 2442.5 | -0.3% against the trailing median |
| wizzair | median_price | pass | 45.99 | within 25% of 59.99 | -23.3% against the trailing median |
| wizzair | snapshot_gap | warn | 1 | 0 | last snapshot 2026-12-14 |

## Last 30 days

Each cell is the worst result that day, with warning and failure counts.

| Date | eurostat | google_flights | ryanair | wizzair |
|---|---|---|---|---|
| 2026-12-16 | pass | fail (0 warn, 2 fail) | warn (2 warn, 0 fail) | warn (2 warn, 0 fail) |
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
| 2026-11-22 | pass | warn (2 warn, 0 fail) | pass | pass |
| 2026-11-21 | pass | warn (1 warn, 0 fail) | pass | pass |
| 2026-11-20 | pass | fail (0 warn, 2 fail) | pass | pass |
| 2026-11-19 | pass | fail (1 warn, 2 fail) | pass | pass |
| 2026-11-18 | pass | pass | warn (1 warn, 0 fail) | pass |
| 2026-11-17 | pass | pass | warn (1 warn, 0 fail) | pass |
