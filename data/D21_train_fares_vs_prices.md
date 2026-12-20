# D21 - Train fares vs prices since 1987

ONS Retail Prices Index (dataset MM23, release 16 Dec 2026). RAIL = RPI: fares & other travel costs: rail fares (series DOCW), index Jan 1987=100. ALL ITEMS = RPI All Items Index (series CHAW), Jan 1987=100. Annual values are the yearly figures from the ONS series pages (annual averages, so 1987 is not exactly 100). Both run 1987-2025, 39 points each, no gaps. Latest monthly values: DOCW 542.6 and CHAW 423.8 (Nov 2026). Monthly values for Jan 2025-Nov 2026 are in the JSON. Verification: each series was read twice (DOCW from www.ons.gov.uk and cy.ons.gov.uk; CHAW from /timeseries/chaw/mm23 and /timeseries/chaw), and every value matched. The DOCW 2025 monthly average (541.66) matches the annual figure of 541.7. Cross-checks against bulletin RPI tables all matched: the Nov 2025 bulletin PDF (Rail fares Jun-Nov 2025: 549.4, 547.9, 553.3, 541.8, 544.1, 549.6; All items Jun-Nov 2025: 404.5 ... 405.6), the Oct 2026 bulletin PDF (Rail fares May-Oct 2026: 549.2, 553.9, 562.2, 556.2, 547.7, 562.5; All items 415.3 ... 424.5) and the bulletin text (RPI annual rate 4.2% in Oct 2026 and 4.5% in Nov 2026, consistent with 424.5/407.4 and 423.8/405.6). The Nov 2026 DOCW value (542.6) is not in a bulletin table that was read. The Nov 2026 bulletin's line that 'rail fares fell 3.4%' is the CPI measure, which includes international rail, not RPI DOCW. Monthly rail values move around since ONS switched to transaction data (2023+), so prefer the annual figures for the video.

Sources:
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/docw/mm23 (DOCW, release 16 Dec 2026)
- https://cy.ons.gov.uk/economy/inflationandpriceindices/timeseries/docw/mm23 (DOCW, second read)
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/chaw/mm23 (CHAW, release 16 Dec 2026)
- https://www.ons.gov.uk/economy/inflationandpriceindices/timeseries/chaw (CHAW, second read)
- https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/consumerpriceinflation/november2025/pdf (cross-check: RPI tables)
- https://www.ons.gov.uk/economy/inflationandpriceindices/bulletins/consumerpriceinflation/october2026/pdf (cross-check: RPI tables)
- https://ons.gov.uk/economy/inflationandpriceindices/bulletins/consumerpriceinflation/latest (Nov 2026 bulletin: RPI 4.5%)

Headline facts (computed from annual values):
- 1987-2025: rail fares x5.38 (100.6 to 541.7), RPI all items x3.95 (101.9 to 402.7). Rail fares rose about 36% more than prices in general.
- Rail fares rose faster than RPI in 28 of 38 years. The exceptions were 1990, 1997, 2000, 2003, 2016, 2017, 2018 and 2021-2023.
- Biggest annual rail rise: 1991, +10.4% (RPI +5.9%). The biggest gap was 2009: rail +5.3% while RPI fell 0.5%.
- Smallest rail rise: 2016, +0.3%. In 2022 RPI jumped 11.6% while rail rose only 5.5%.

| Year | Rail fares (DOCW) | RPI all items (CHAW) |
|---|---|---|
| 1987 | 100.6 | 101.9 |
| 1988 | 107.6 | 106.9 |
| 1989 | 117.4 | 115.2 |
| 1990 | 127.7 | 126.1 |
| 1991 | 141.0 | 133.5 |
| 1992 | 151.3 | 138.5 |
| 1993 | 161.9 | 140.7 |
| 1994 | 169.1 | 144.1 |
| 1995 | 176.6 | 149.1 |
| 1996 | 183.2 | 152.7 |
| 1997 | 187.5 | 157.5 |
| 1998 | 195.2 | 162.9 |
| 1999 | 202.3 | 165.4 |
| 2000 | 205.8 | 170.3 |
| 2001 | 213.7 | 173.3 |
| 2002 | 218.6 | 176.2 |
| 2003 | 222.3 | 181.3 |
| 2004 | 230.8 | 186.7 |
| 2005 | 240.1 | 192.0 |
| 2006 | 249.7 | 198.1 |
| 2007 | 262.5 | 206.6 |
| 2008 | 273.9 | 214.8 |
| 2009 | 288.5 | 213.7 |
| 2010 | 311.6 | 223.6 |
| 2011 | 333.8 | 235.2 |
| 2012 | 349.8 | 242.7 |
| 2013 | 364.5 | 250.1 |
| 2014 | 376.7 | 256.0 |
| 2015 | 384.6 | 258.5 |
| 2016 | 385.6 | 263.1 |
| 2017 | 396.4 | 272.5 |
| 2018 | 408.6 | 281.6 |
| 2019 | 425.1 | 288.8 |
| 2020 | 434.6 | 293.1 |
| 2021 | 446.4 | 305.0 |
| 2022 | 471.0 | 340.3 |
| 2023 | 494.0 | 373.3 |
| 2024 | 512.8 | 386.7 |
| 2025 | 541.7 | 402.7 |

Monthly (latest two): 2026-10 DOCW 562.5, CHAW 424.5; 2026-11 DOCW 542.6, CHAW 423.8.
