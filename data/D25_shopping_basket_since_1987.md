# D25 - What your shopping basket cost in 1987 vs now

ONS Retail Prices Index average prices (dataset MM23, "RPI: Ave price - ..." series), UK average of the prices collected for the RPI, in **pence**. Annual values as published on each ONS series page (release 16 Dec 2026; CZMK page release 18 Nov 2026). Series IDs and units verified against the page titles: CZOH "RPI: Ave price - Bread: white loaf, sliced, 800g"; CZNT "RPI :Ave price - Milk: Pasteurised, per pint"; CZNU "RPI: Ave price - Eggs: size 4 (55-60g), per dozen"; CZNN "RPI: Ave price - Sugar: Granulated, per Kg"; CZMP "RPI: Ave price - Cigarettes 20 king size filter"; CZMK "RPI: Ave price - Ultra low sulphur/Unleaded petrol, per litre". **All six are discontinued**: monthly values stop at Jan 2025 (eggs at Jan 2022), so the last annual value is 2024 (eggs 2021). The Dec 2026 pages show nothing later; the series are NOT extended. Petrol starts Feb 1990 (first annual 1990). Eggs are size 4 (55-60g, roughly "medium/large"), not "large". No lager series was found (only draught bitter CZMT, see D11); butter CZOB (Home produced, 250g) ends Jan 2013 and was not used; CZOG is the *unwrapped* white loaf and was not used. No Shopping prices comparison tool values were added (interactive tool, not readable as text).

Verification: every series read twice. CZNU, CZNN, CZMP: www.ons.gov.uk and cy.ons.gov.uk copies, all values matched. CZNT and CZMK: two separate fetches of the same www page (both from the same stored copy), all values matched (cy copies were blocked). CZOH: current cy page, plus superseded version v100 (14 Feb 2024), identical for 1985-2023; the 2024 value (140) is from the current page only (all 2024 monthly values 137-140, consistent). Cross-check vs independent official text (Hansard HC Deb 26 July 1993 vol 229 c734W, MAFF answer quoting "annual averages of the prices used for calculating the retail prices index"): 800g white sliced loaf 50p/53p/54p (1990/91/92) = CZOH 50/53/54 exactly; 1 pint pasteurised milk 31p/32p/34p = CZNT 30.5/32.4/33.9 rounded; draught bitter 109/124/131p = CZMT (D11). The latest values (2024) could NOT be cross-checked against independent official text. RPI all-items comparison uses CHAW annual values from D21_train_fares_vs_prices (another agent's verified read): 1987 101.9, 1990 126.1, 2021 305.0, 2024 386.7, 2025 402.7.

Sources:
- https://cy.ons.gov.uk/economy/inflationandpriceindices/timeseries/czoh/mm23 (CZOH, release 16 Dec 2026)
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/czoh/mm23/previous/v100 (CZOH superseded v100, 14 Feb 2024, cross-read)
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/cznt/mm23 (CZNT)
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/cznu/mm23 and https://cy.ons.gov.uk/economy/inflationandpriceindices/timeseries/cznu/mm23 (CZNU)
- https://cy.ons.gov.uk/economy/inflationandpriceindices/timeseries/cznn/mm23 and https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/cznn (CZNN)
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/czmp/mm23 and https://cy.ons.gov.uk/economy/inflationandpriceindices/timeseries/czmp/mm23 (CZMP)
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/czmk/mm23 (CZMK, release 18 Nov 2026)
- https://api.parliament.uk/historic-hansard/written-answers/1993/jul/26/food-prices (cross-check, RPI annual average prices 1990-92)
- https://api.parliament.uk/historic-hansard/written_answers/1993/jan/12/food-prices (January prices 1985-92, loose consistency only: milk 25.0p Jan 1987 etc.)
- RPI CHAW: see /root/media/data/D21_train_fares_vs_prices.md

Headline facts (first annual value -> last annual value; RPI all items over the same years):
- Cigarettes, 20 king size filter (CZMP): 143p (1987) -> 1585p (2024) = x11.08; RPI all items CHAW same years x3.79
- Unleaded petrol, per litre (CZMK): 42p (1990) -> 141p (2024) = x3.36; RPI all items CHAW same years x3.07
- White sliced bread, 800g loaf (CZOH): 44p (1987) -> 140p (2024) = x3.18; RPI all items CHAW same years x3.79
- Milk, pasteurised, per pint (CZNT): 25.2p (1987) -> 65.1p (2024) = x2.58; RPI all items CHAW same years x3.79
- Sugar, granulated, per kg (CZNN): 49.1p (1987) -> 116.6p (2024) = x2.37; RPI all items CHAW same years x3.79
- Eggs, size 4 (55-60g), per dozen (CZNU): 95p (1987) -> 174p (2021) = x1.83; RPI all items CHAW same years x2.99
- Fastest riser: 20 cigarettes, x11.08 (143p -> £15.85), about 3x faster than RPI (x3.79). Every food item rose LESS than RPI: bread x3.18, milk x2.58, sugar x2.37, eggs x1.83 (to 2021).
- Basket 1987 (loaf + pint of milk + dozen eggs + 1kg sugar) = 213.3p. Same four in 2021 (last year all four exist) = 107+42.9+174+71.1 = 395.0p (x1.85), vs RPI 1987-2021 x2.99.
- Biggest one-year jumps: sugar +36.7% (2023), eggs +34.0% (2008), milk +33.3% (2022), bread +32.2% (2008), petrol +26.0% (2022, peak 165p).
- Bread was cheaper in 2016 (100p) than in 2009 (123p); sugar in 2016 (62.4p) was barely above 1988 (53.4p).

Last monthly values: Jan 2025 bread 140p, milk 65.0p, sugar 113.0p, cigarettes 1660p, petrol 137p; eggs Jan 2022 180p.

Annual values (pence):

| Year | Bread 800g sliced (CZOH) | Milk pint (CZNT) | Eggs dozen (CZNU) | Sugar 1kg (CZNN) | 20 cigarettes (CZMP) | Petrol litre (CZMK) |
|---|---|---|---|---|---|---|
| 1987 | 44 | 25.2 | 95 | 49.1 | 143 |  |
| 1988 | 46 | 26.2 | 95 | 53.4 | 148 |  |
| 1989 | 49 | 28.0 | 99 | 57.4 | 151 |  |
| 1990 | 50 | 30.5 | 105 | 61.5 | 164 | 42 |
| 1991 | 53 | 32.4 | 99 | 65.9 | 186 | 45 |
| 1992 | 54 | 33.9 | 105 | 64.9 | 207 | 46 |
| 1993 | 55 | 34.3 | 110 | 69.1 | 224 | 49 |
| 1994 | 50 | 36.0 | 118 | 65.2 | 241 | 51 |
| 1995 | 52 | 36.1 | 118 | 69.0 | 259 | 54 |
| 1996 | 55 | 35.9 | 136 | 75.6 | 273 | 56 |
| 1997 | 52 | 35.1 | 138 | 75.8 | 294 | 62 |
| 1998 | 51 | 34.1 | 131 | 67.3 | 319 | 65 |
| 1999 | 51 | 34.2 | 138 | 58.9 | 358 | 70 |
| 2000 | 52 | 34.2 | 138 | 55.2 | 391 | 80 |
| 2001 | 51 | 36.6 | 152 | 57.1 | 412 | 76 |
| 2002 | 57 | 36.3 | 152 | 61.8 | 414 | 74 |
| 2003 | 58 | 36.6 | 154 | 69.0 | 424 | 76 |
| 2004 | 64 | 35.2 | 155 | 73.8 | 439 | 80 |
| 2005 | 71 | 34.9 | 155 | 73.7 | 457 | 87 |
| 2006 | 81 | 34.8 | 165 | 73.8 | 476 | 91 |
| 2007 | 90 | 36.8 | 194 | 76.9 | 502 | 94 |
| 2008 | 119 | 42.1 | 260 | 83.5 | 531 | 107 |
| 2009 | 123 | 44.1 | 274 | 95.7 | 543 | 100 |
| 2010 | 120 | 44.2 | 283 | 94.7 | 586 | 117 |
| 2011 | 120 | 45.3 | 290 | 102.3 | 652 | 133 |
| 2012 | 124 | 46.0 | 282 | 97.7 | 710 | 136 |
| 2013 | 130 | 46.0 | 278 | 93.1 | 776 | 134 |
| 2014 | 116 | 46.2 | 260 | 90.8 | 840 | 128 |
| 2015 | 104 | 43.3 | 229 | 73.7 | 888 | 111 |
| 2016 | 100 | 42.7 | 208 | 62.4 | 930 | 109 |
| 2017 | 103 | 43.2 | 203 | 67.8 | 954 | 118 |
| 2018 | 106 | 44.1 | 196 | 74.5 | 1023 | 125 |
| 2019 | 106 | 44.1 | 195 | 75.1 | 1077 | 125 |
| 2020 | 105 | 43.1 | 196 | 73.0 | 1111 | 114 |
| 2021 | 107 | 42.9 | 174 | 71.1 | 1152 | 131 |
| 2022 | 123 | 57.2 |  | 81.0 | 1261 | 165 |
| 2023 | 137 | 67.2 |  | 110.7 | 1425 | 148 |
| 2024 | 140 | 65.1 |  | 116.6 | 1585 | 141 |
