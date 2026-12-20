# D24 — What's happened to Christmas prices since 1996?

UK Consumer Prices Index (CPI), **index values, 2015=100**, annual figures as published on the ONS MM23 time-series pages (1996-2025), for six "Christmas" CPI classes plus all items. An index of 100 = average 2015 price level; e.g. TVs at 678.3 in 1996 means the same quality-adjusted TV basket cost 6.8x its 2015 price. These are quality-adjusted price indices, not shelf prices. Release: 16 Dec 2026 (D7EN read from the 21 Oct 2026 release; D7FF from 18 Nov 2026).

Series (titles verified on the pages):
- D7BT — CPI INDEX 00: ALL ITEMS 2015=100
- D7CA — CPI INDEX 02.1 : ALCOHOLIC BEVERAGES 2015=100
- D7DC — CPI INDEX 01.1.8 : SUGAR, JAM, HONEY, SYRUPS, CHOCOLATE & CONFECTIONERY 2015=100
- D7EN — CPI INDEX 09.1.1 : Reception and reproduction of sound and pictures 2015=100
- D7FF — CPI INDEX 09.3.1 : GAMES TOYS AND HOBBIES 2015=100
- D7FM — CPI INDEX 09.5.3/4 :MISC. PRINTED MATTER STATIONERY & DRAWING MATERIALS 2015=100

Dropped (no verified index page could be fetched — the fetch tool's permission prompts timed out): 01.1.2 Meat (D7D6), 01.1.6 Fruit, 03.1 Clothing, 09.6 Package holidays (D7FN), 11.1 Catering services.

Sources:
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7bt
- https://cy.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7ca/mm23
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7dc/mm23
- https://cy.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7en/mm23
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7ff/mm23
- https://ons.gov.uk/economy/inflationandpriceindices/timeseries/d7fm/mm23
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/d7g7 (CPI annual rate, all items — cross-check)
- https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/consumerpriceinflation/november2026 (16 Dec 2026)
- https://fred.stlouisfed.org/data/CP0118GBM086NEST and https://fred.stlouisfed.org/data/CP0210GBM086NEST (Eurostat HICP for UK — cross-check)

Verification: every series read twice in separate fetches (full yearly table both times); both reads matched exactly. Cross-checks: (1) bulletin "The Consumer Prices Index (CPI) rose by 3.6% in the 12 months to November 2026" vs D7BT Nov 2025 139.5 → Nov 2026 144.5 = 3.6% ✓; (2) year-on-year changes of D7BT annual values match ONS published annual rates (D7G7, e.g. 2022 9.1%, 2023 7.3%, 2025 3.4%) within rounding ✓; (3) Dec 1996 / Dec 2010 / Dec 2019 monthly values for D7DC (54.6 / 87.2 / 101.9) and D7CA (77.6 / 88.7 / 98.1) are identical to Eurostat HICP on FRED ✓.

Latest monthly: all items Nov 2026 144.5; alcohol Nov 2026 121.8; sweets/chocolate Nov 2026 147.9; TVs Sep 2026 75.6 (stored copy); toys Oct 2026 111.9; stationery Nov 2026 136.9.

Change 1996 → 2025:

| Series | 1996 | 2025 | Multiple |
|---|---|---|---|
| TVs, audio & video equipment (09.1.1, D7EN) | 678.3 | 80.0 | 0.12x (-88%) |
| Games, toys & hobbies (09.3.1, D7FF) | 170.7 | 108.6 | 0.64x (-36%) |
| Alcoholic beverages (02.1, D7CA) | 78.7 | 123.2 | 1.56x (+56%) |
| Misc. printed matter, stationery & drawing materials (09.5.3/4, D7FM) | 73.9 | 135.0 | 1.83x (+83%) |
| All items (00, D7BT) | 68.8 | 138.4 | 2.01x (+101%) |
| Sugar, jam, honey, syrups, chocolate & confectionery (01.1.8, D7DC) | 54.0 | 147.3 | 2.73x (+173%) |

| Year | All items (D7BT) | Alcohol (D7CA) | Sweets & chocolate (D7DC) | TVs & AV (D7EN) | Toys & games (D7FF) | Stationery (D7FM) |
|---|---|---|---|---|---|---|
| 1996 | 68.8 | 78.7 | 54.0 | 678.3 | 170.7 | 73.9 |
| 1997 | 70.1 | 79.2 | 55.6 | 630.5 | 169.4 | 72.8 |
| 1998 | 71.2 | 80.9 | 56.2 | 571.5 | 166.3 | 74.7 |
| 1999 | 72.1 | 81.7 | 57.0 | 497.4 | 159.5 | 76.4 |
| 2000 | 72.7 | 81.7 | 57.4 | 437.0 | 149.6 | 77.9 |
| 2001 | 73.6 | 82.0 | 58.2 | 402.8 | 146.2 | 78.4 |
| 2002 | 74.5 | 82.1 | 59.5 | 369.9 | 138.6 | 80.0 |
| 2003 | 75.5 | 81.6 | 61.7 | 326.2 | 128.1 | 80.5 |
| 2004 | 76.5 | 81.2 | 63.3 | 289.7 | 122.3 | 80.5 |
| 2005 | 78.1 | 80.6 | 65.1 | 253.2 | 118.8 | 80.1 |
| 2006 | 79.9 | 80.9 | 67.5 | 219.2 | 113.9 | 80.2 |
| 2007 | 81.8 | 81.6 | 69.9 | 192.9 | 111.0 | 79.1 |
| 2008 | 84.7 | 84.2 | 74.9 | 165.8 | 107.7 | 80.6 |
| 2009 | 86.6 | 88.0 | 80.2 | 154.5 | 108.5 | 84.7 |
| 2010 | 89.4 | 90.8 | 84.7 | 142.9 | 107.8 | 89.4 |
| 2011 | 93.4 | 96.1 | 91.0 | 130.2 | 103.3 | 93.2 |
| 2012 | 96.1 | 98.8 | 95.6 | 121.2 | 102.4 | 94.8 |
| 2013 | 98.5 | 102.2 | 98.4 | 114.7 | 102.5 | 97.5 |
| 2014 | 100.0 | 102.6 | 100.2 | 108.8 | 101.9 | 99.5 |
| 2015 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 | 100.0 |
| 2016 | 100.7 | 96.8 | 98.4 | 95.7 | 99.0 | 101.9 |
| 2017 | 103.4 | 99.1 | 99.9 | 101.6 | 98.4 | 106.2 |
| 2018 | 105.9 | 100.0 | 101.6 | 96.2 | 100.5 | 108.6 |
| 2019 | 107.8 | 101.0 | 102.8 | 88.6 | 100.4 | 111.1 |
| 2020 | 108.7 | 102.0 | 103.5 | 84.8 | 102.6 | 113.6 |
| 2021 | 111.6 | 103.3 | 103.6 | 87.9 | 106.2 | 115.2 |
| 2022 | 121.7 | 105.8 | 110.1 | 85.3 | 108.9 | 122.7 |
| 2023 | 130.5 | 114.0 | 126.4 | 86.4 | 112.1 | 129.2 |
| 2024 | 133.9 | 119.0 | 134.3 | 84.3 | 109.6 | 132.0 |
| 2025 | 138.4 | 123.2 | 147.3 | 80.0 | 108.6 | 135.0 |
