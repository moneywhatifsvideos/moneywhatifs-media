# D23 (backup) - UK rents vs prices: CPI actual rents index vs CPI all items, 1988-2025

Two ONS consumer price index series from dataset MM23 (release 16 December 2026), both index 2015=100. RENTS = CPI INDEX 04.1 Actual rents for housing (series D7CE; series-page title "CPI INDEX 04.1 : ACTUAL RENTS FOR HOUSING 2015=100"), which measures rents paid by all tenants (private and social), not new lets. PRICES = CPI INDEX 00 All items (series D7BT). Annual values are ONS published annual averages (1988-2025, 38 points each, no gaps); monthly single-month values are given for Jan 2025-Nov 2026 (latest month Nov 2026). The "rebased" columns (1988=100) are computed from the published values. Each series was read twice in separate extractions and the reads matched; D7BT 1988-2010 also matched the superseded 20 Dec 2023 version (v99). Cross-checks: the ONS bulletin's "CPI rose by 3.6% in the 12 months to November 2026" matches 144.5/139.5; the published CPI annual rates (D7G7) for 2022 (9.1%) and 2025 (3.4%) match the D7BT index changes; the OECD quarterly CPI actual-rentals index for the UK (via FRED) averages to the same 2000, 2010 and 2020 annual values (67.7, 87.5, 105.4).

Sources:
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7ce (D7CE, MM23, release 16 Dec 2026)
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7bt (D7BT, MM23, release 16 Dec 2026)
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7bt/mm23/previous/v99 (D7BT, 20 Dec 2023 version, second read of 1988-2010)
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7g7 (CPI annual rate, cross-check)
- https://ons.gov.uk/economy/inflationandpriceindices/bulletins/consumerpriceinflation/latest (Consumer price inflation, UK: November 2026, 16 Dec 2026)
- https://fred.stlouisfed.org/data/GBRCP040100IXOBQ (OECD CPI actual rentals for housing, UK, quarterly; cross-check)

Headline facts (computed):
- Since 1988 rents have risen 4.04x (32.8 to 132.5); overall prices 2.79x (49.6 to 138.4).
- Rents rose faster than CPI in 26 of 37 years (1989-2025). Biggest annual rent rise: 1991, +11.6%.
- Since 2015 prices have outpaced rents (rents x1.325, CPI x1.384), because CPI jumped in 2022-23; since 2024 rents are again rising faster (2024: rents +7.2% vs CPI +2.6%; 2025: +5.4% vs +3.4%).
- Latest (Nov 2026): rents index 139.7 (+4.1% y/y) vs CPI 144.5 (+3.6% y/y).

| Year | Rents index (D7CE) | CPI all items (D7BT) | Rents rebased 1988=100 | CPI rebased 1988=100 |
|---|---|---|---|---|
| 1988 | 32.8 | 49.6 | 100.0 | 100.0 |
| 1989 | 35.7 | 52.2 | 108.8 | 105.2 |
| 1990 | 39.8 | 55.9 | 121.3 | 112.7 |
| 1991 | 44.4 | 60.1 | 135.4 | 121.2 |
| 1992 | 48.1 | 62.6 | 146.6 | 126.2 |
| 1993 | 51.6 | 64.2 | 157.3 | 129.4 |
| 1994 | 54.4 | 65.5 | 165.9 | 132.1 |
| 1995 | 57.2 | 67.2 | 174.4 | 135.5 |
| 1996 | 59.9 | 68.8 | 182.6 | 138.7 |
| 1997 | 61.8 | 70.1 | 188.4 | 141.3 |
| 1998 | 63.7 | 71.2 | 194.2 | 143.5 |
| 1999 | 65.6 | 72.1 | 200.0 | 145.4 |
| 2000 | 67.7 | 72.7 | 206.4 | 146.6 |
| 2001 | 70.0 | 73.6 | 213.4 | 148.4 |
| 2002 | 71.8 | 74.5 | 218.9 | 150.2 |
| 2003 | 72.9 | 75.5 | 222.3 | 152.2 |
| 2004 | 74.5 | 76.5 | 227.1 | 154.2 |
| 2005 | 77.1 | 78.1 | 235.1 | 157.5 |
| 2006 | 79.5 | 79.9 | 242.4 | 161.1 |
| 2007 | 82.0 | 81.8 | 250.0 | 164.9 |
| 2008 | 84.8 | 84.7 | 258.5 | 170.8 |
| 2009 | 86.3 | 86.6 | 263.1 | 174.6 |
| 2010 | 87.5 | 89.4 | 266.8 | 180.2 |
| 2011 | 89.7 | 93.4 | 273.5 | 188.3 |
| 2012 | 92.7 | 96.1 | 282.6 | 193.7 |
| 2013 | 95.0 | 98.5 | 289.6 | 198.6 |
| 2014 | 97.2 | 100.0 | 296.3 | 201.6 |
| 2015 | 100.0 | 100.0 | 304.9 | 201.6 |
| 2016 | 101.8 | 100.7 | 310.4 | 203.0 |
| 2017 | 102.7 | 103.4 | 313.1 | 208.5 |
| 2018 | 103.2 | 105.9 | 314.6 | 213.5 |
| 2019 | 103.9 | 107.8 | 316.8 | 217.3 |
| 2020 | 105.4 | 108.7 | 321.3 | 219.2 |
| 2021 | 107.2 | 111.6 | 326.8 | 225.0 |
| 2022 | 110.9 | 121.7 | 338.1 | 245.4 |
| 2023 | 117.3 | 130.5 | 357.6 | 263.1 |
| 2024 | 125.7 | 133.9 | 383.2 | 270.0 |
| 2025 | 132.5 | 138.4 | 404.0 | 279.0 |

Monthly (single month):

| Month | Rents index (D7CE) | CPI all items (D7BT) |
|---|---|---|
| 2025-01 | 130.6 | 135.4 |
| 2025-02 | 131.0 | 136.0 |
| 2025-03 | 131.3 | 136.5 |
| 2025-04 | 131.7 | 138.2 |
| 2025-05 | 131.9 | 138.4 |
| 2025-06 | 132.2 | 138.9 |
| 2025-07 | 132.7 | 139.0 |
| 2025-08 | 133.0 | 139.3 |
| 2025-09 | 133.4 | 139.3 |
| 2025-10 | 133.8 | 139.8 |
| 2025-11 | 134.2 | 139.5 |
| 2025-12 | 134.3 | 140.1 |
| 2026-01 | 134.7 | 139.5 |
| 2026-02 | 135.1 | 140.1 |
| 2026-03 | 135.4 | 141.0 |
| 2026-04 | 136.3 | 142.1 |
| 2026-05 | 136.4 | 142.4 |
| 2026-06 | 136.7 | 142.5 |
| 2026-07 | 138.1 | 142.9 |
| 2026-08 | 138.6 | 143.6 |
| 2026-09 | 139.0 | 144.1 |
| 2026-10 | 139.5 | 144.9 |
| 2026-11 | 139.7 | 144.5 |
