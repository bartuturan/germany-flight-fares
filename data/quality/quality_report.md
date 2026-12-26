# Data quality

Latest check: 2026-12-26

| Source | Check | Status | Value | Expected | Detail |
|---|---|---|---|---|---|
| google_flights | data_present | pass | 92 | >0 |  |
| google_flights | columns | pass |  |  |  |
| google_flights | invalid_rows | pass | 0 | 0 |  |
| google_flights | coverage | pass | 1.0 | >=0.95 | 92 of 92 found |
| google_flights | duplicates | pass | 0 | 0 |  |
| google_flights | price_range | pass | 0 | 0 | min 59, max 772; allowed 10 to 10000 |
| google_flights | row_count | pass | 92 | within 20% of 92.5 | -0.5% against the trailing median |
| google_flights | median_price | pass | 112.0 | within 25% of 115 | -2.6% against the trailing median |
| google_flights | snapshot_gap | warn | 1 | 0 | last snapshot 2026-12-24 |

## Last 30 days

Each cell is the worst result that day, with warning and failure counts.

| Date | eurostat | google_flights | ryanair | wizzair |
|---|---|---|---|---|
| 2026-12-26 | not checked | warn (1 warn, 0 fail) | not checked | not checked |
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
| 2026-12-01 | pass | fail (0 warn, 2 fail) | pass | pass |
| 2026-11-30 | pass | pass | pass | pass |
| 2026-11-29 | pass | fail (0 warn, 2 fail) | pass | pass |
| 2026-11-28 | pass | pass | pass | pass |
| 2026-11-27 | pass | pass | pass | pass |
