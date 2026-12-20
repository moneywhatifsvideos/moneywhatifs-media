# Idea bank (rolling)

Each idea gives the title, the hook, the twist or reveal, why it should work, and (for data ideas) the source. Production runs mark an idea **USED (date)** when they make it. Keep about 60 open ideas at most. Trending ideas carry a "use by" date; delete them once it has passed.

Added 21 Nov 2026 unless stated; the "Added 28 Nov" blocks come from research/2026-11-28.md the "Added 5 Dec" blocks from research/2026-12-05.md the "Added 12 Dec" blocks from research/2026-12-12.md and the "Added 19 Dec" blocks from research/2026-12-19.md (5, 12 and 19 Dec: expired and weakest ideas removed to keep about 60 open). Facts come from this week's report (research/2026-11-21.md). Check every figure against the source before scripting.

## Data video ideas

1. **Is your pay rise beating prices? Pay vs prices, 2000–2026** (line race) USED (13 Dec 2026, D19)
   - Hook: "Your pay rise this year was worth 0.4%."
   - Reveal: the years when prices beat pay.
   - Why: real pay is in the news (ONS, 17 Nov), and it's a "how do you compare" angle.
   - Source: ONS EARN01 average weekly earnings (2000–2026, XLS) plus ONS CPI annual rate series D7G7 (1989–2026).
2. **What a 55-litre tank of petrol cost, 2003–2026** USED (29 Nov 2026) (line race; made as D12 petrol + diesel)
   - Hook: "Filling up used to cost £__."
   - Reveal: fuel is up 33% in a year (ONS CPI, Oct 2026).
   - Why: petrol is the top inflation story now.
   - Source: DESNZ weekly road fuel prices CSVs (2003–2017 and 2018–2026).
4. **Top 10 best-paid jobs in the UK, 2026** (bar ranking)
   - Hook: "Where does your job rank?"
   - Reveal: the median full-time salary is just £40,911.
   - Why: "where do you rank" is the biggest UK money pattern (Damien 831K).
   - Source: ONS ASHE 2026, Table 14 by occupation (XLSX, published 22 Oct 2026).
6. **Minimum wage: £3.60 to £13.21** USED (22 Nov 2026) (line race, 1999–2027)
   - Hook: "Your first job paid __ an hour."
   - Reveal: pay roughly 3.7x, compared with what prices did over the same years.
   - Why: the April 2027 rate was set at the Budget; nostalgia plus comparing yourself.
   - Source: Low Pay Commission reports (rates since 1999, PDF; take the tables by hand).
7. **Mortgage rates vs savings rates since 1995** (two-line race)
   - Hook: "The bank pays you __ and charges you __."
   - Reveal: the gap during the 2008–2021 low-rate years.
   - Why: rates rose in November, and Moneyfacts says 7 in 10 providers didn't pass it on.
   - Source: Bank of England Bankstats G1.3 quoted household rates (mostly 1995 onwards, Interactive Database).
8. **First-time buyer house prices by region** (bar race)
   - Hook: "Your first home cost __ in 2005."
   - Reveal: where first-time buyers got priced out the fastest.
   - Why: a different angle to D02, which covered all buyers. First Time Buyer ISA news.
   - Source: HM Land Registry UK HPI First-Time-Buyer CSV files (from 1995; Scotland from 2004, Northern Ireland from 2005).
10. **What £100 from 1989 buys today** USED (22 Nov 2026) (shrinking-banknote line race)
    - Hook: "Your £100 has been shrinking for 37 years."
    - Reveal: how much it's worth today.
    - Why: then-vs-now posts go viral (Full Fact, Jan 2026), and ours is sourced.
    - Source: ONS CPI annual rate D7G7 (1989–2026), compounded.

### Added 28 Nov 2026
11. **The price of a pint, 1987–2026** USED (29 Nov 2026) (line race; D11, ONS series ends Jan 2025) · Hook: "Your dad's pint cost __p." · Reveal: how far the pint outran pay. · Why: sourced then-vs-now (Full Fact shows the unsourced ones go viral and get things wrong). · Source: ONS RPI average price CZMT (pint of bitter, 1987–2022; superseded series, so use the corrected version it links to) plus the ONS Shopping Prices Comparison Tool (2020–now).
14. **Council tax since 1993: £__ to £__** USED (29 Nov 2026) (line race, England average Band D; D10) · Hook: "Your council tax has tripled. Did your bins?" · Reveal: the multiple, compared with CPI. · Why: the £100 band A–D payment arrives in January. · Source: MHCLG Live Tables on Council Tax (1993-94 to 2026-27).
19. **330 years of interest rates: is 4% actually high?** USED (29 Nov 2026) (line race; D13 covers 1975–2026 only) · Hook: "Rates went UP. Is that bad?" · Reveal: 4% is roughly the long-run normal; 0.1% was the odd one out. · Why: Bank Rate is 4.00% and a 17 Dec rise is priced in. · Source: BoE Millennium of Macroeconomic Data v3.1 (to 2016) plus BoE Bank Rate database (1694–now).

### Added 5 Dec 2026
21. **Richest UK regions: disposable income per head, 1997–2024** (bar race) · Hook: "Where does your region rank?" · Reveal: London pulls away; the region at the bottom. · Why: "Where do you live?" (D02) is our best data video; "where do you rank" is the top pattern. · Source: ONS regional GDHI, all ITL regions XLSX (1997–2024, released 19 Aug 2026).
22. **What income puts you in the top 1%? 1992–2024** (line race of the 10th, 50th, 90th, 99th percentiles) · Hook: "The top 1% starts at £__." · Reveal: how far the 99th line pulled away from the median. · Why: Fraz 405K (78×) and Jack 44× with "average Brit" hooks. Differs from idea 5 (one year, ASHE) because it's 30 years of HMRC data. · Source: HMRC Table 3.1a, percentile points of total income before and after tax, 1992-93 to 2023-24 (ODS).
23. **Britain's December credit card bill, 1993–2025** (bar race of December net card borrowing by year) · Hook: "Every December we put £__ more on cards." · Reveal: the record December, against this year. · Why: debt shocks are our winner (G05 485); seasonal. · Source: BoE Database, credit card lending VZQX (full code probably LPMVZQX; confirm), monthly from Apr 1993. Use by 15 Jan.
### Added 12 Dec 2026
29. **Every energy price cap, 2019–2027** (line race, quarterly typical bill) USED (13 Dec 2026, D14) · Hook: "On 1 Jan your energy cap hits £2,166. In 2019 it was £__." · Reveal: the 2022–23 peak vs the new cap (check values). · Why: the 26% rise lands 1 Jan; Full Fact's 8 Dec check on viral energy-bill claims shows the appetite. · Source: Ofgem energy price cap levels page (quarterly tables and spreadsheets, Jan 2019–Mar 2027).
30. **The deposit penalty: 2-year fix at 75% vs 90% vs 95% LTV** (line race) · Hook: "Same house. A smaller deposit costs you __% more." · Reveal: the gap at its widest (2022–23?) and today. · Why: housing is our winner (G06 892, D02 274); mortgage rates at a 3-year high. · Source: BoE quoted household interest rates by LTV (monthly; 75% from 1995, some LTV series from 2011 or 2012; check each series).
31. **New build vs existing homes: the new-build premium, 1995–2026** (two-line race) · Hook: "A new build costs __% more. Then you sell it." · Reveal: how wide the premium got. · Why: "Your First Home" scheme opens in February (Trustnet); housing wins. · Source: HM Land Registry UK HPI full file (new build vs existing, 1995 on).
32. **Britain's student debt: £294.6bn and rising** (line race of outstanding balance) · Hook: "Students owe more than __." · Reveal: £294.6bn in 2025-26 against 2013-14 (check the start value). · Why: the Lifelong Learning Entitlement starts 1 Jan; a "debt shock" angle. · Source: DfE Student Loans in England 2025-26 (balances from 2013-14, repayments from 2006-07).
33. **How much Brits put in ISAs each year** (bar race by tax year) · Hook: "Brits put £135.7bn into ISAs last year." · Reveal: cash vs stocks and shares over time, and the year cash won. · Why: January ISA season; the £20K limit was kept at the Budget. · Source: HMRC Annual Savings Statistics 2026 (£135.7bn in 2024-25, 16.8m accounts; check the first year in the tables).
34. **Shopping basket 2020 vs 2026: the 10 items that rose the most** (bar ranking) · Hook: "One item in your basket is up __%." · Reveal: the biggest riser, plus a shrinkflation note. · Why: Action for Children's Christmas dinner (+54% in 10 years) and "then vs now" keep going viral; ours is sourced. · Source: ONS Shopping Prices Comparison Tool (650+ items from Jan 2020, "download all data").
35. **Bank Rate vs your credit card rate, 1995–2026** (two-line race) · Hook: "Bank Rate fell to 0.1%. Your card didn't." · Reveal: the card rate barely moved while Bank Rate collapsed. · Why: debt shocks are our second winner (G05 485); the 17 Dec decision. · Source: BoE quoted household rates, credit card series, plus the BoE Bank Rate database.

### Added 19 Dec 2026
37. **Years of pay to buy a home: the 10 least affordable places in Britain** (bar countdown to #1) · Hook: "In one London borough a home costs 27 years of pay." · Reveal: Kensington and Chelsea 27.1× vs England 7.7×, then 1997 vs now for your region. · Why: "where do you rank" + countdown format (rec 3); housing is our winner. Different from D07 (minimum wage, regions only). · Source: ONS house price to workplace-based earnings ratio (1997 on, regions and 318 local authorities, XLSX).
38. **Train fares vs prices since 1987** USED (20 Dec 2026, D21) (two-line race) · Hook: "Train tickets are up 5.4 times since 1987. Prices? __." · Reveal: rail fares index 542.6 vs CPI over the same years; then the PM's 60p-a-mile cap. · Why: gov.uk 10-year plan, 17 Dec; commuters' pain point in January. · Source: ONS RPI rail fares index DOCW (monthly, Jan 1987 = 100 to Nov 2026) plus CPI D7G7 (from 1989; or RPI all-items CHAW from 1987).
39. **How much of every £100 do Brits save? 1963–2026** (line race) · Hook: "Out of every £100, Brits save £9." · Reveal: the 2020 lockdown spike, the lows, and today's 9.0%. · Why: "are you above or below" hook; January saving goals. · Source: ONS household saving ratio NRJS (1963 – 2026 Q2, quarterly).
40. **Rent race: London vs every region, 2005–2026** USED (20 Dec 2026, D23, as CPI rents vs prices) (bar or line race) · Hook: "Your rent has gone up __% since 2005." · Reveal: which region's rents rose fastest (it might not be London). · Why: housing wins; a "your region vs London" head-to-head (rec 3). · Source: ONS Price Index of Private Rents historical series (Jan 2005 – Feb 2025) plus the 16 Dec 2026 monthly PIPR file (check regional years).
41. **Which tax makes the government the most money?** (bar race by tax, 2006-07 to 2025-26) · Hook: "£937.8bn in tax last year. Guess number 1." · Reveal: income tax vs NICs vs VAT, and the fast risers (stamp duty, inheritance tax). · Why: countdown/guess format; Budget aftermath. · Source: HMRC tax and NICs receipts for the UK (annual 2006-07 to 2025-26, ODS).
42. **How Brits go broke: bankruptcies vs IVAs vs DROs since 2000** (line race) · Hook: "October was the 3rd-worst month on record." · Reveal: 13,187 insolvencies in October 2026; IVAs overtook bankruptcy. End with where to get free help (StepChange, National Debtline). · Why: debt shocks are our second-best theme (G05 486); January debt season. · Source: Insolvency Service individual insolvency statistics (monthly from Jan 2000, CSV; long-run file to check).
43. **Who owned a home at 30: then vs now** (bar race by age group) · Hook: "Your parents owned a home at 30. Did you?" · Reveal: the drop in ownership among 25–34s. · Why: identity + housing; pairs with Mindset 30. · Source: English Housing Survey FC2101, % of each age group who own (ODS; check the first year).
44. **UK vs USA: pay, house prices and petrol** (head-to-head race; pilot for rec 3) · Hook: "Same job, two countries. Who's richer?" · Reveal: median pay vs typical house vs a tank of fuel in each. · Why: Money Stories' "UK vs USA" was its best; X vs Y races are 17–48× outliers (@DataVisualization2). · Source: ONS ASHE (median £40,911) and UK HPI; US side needs official BLS / FHFA / EIA figures (find before scripting).

## What If ideas

1. **What if you had to live on the state pension?** USED (22 Nov 2026)
   - Hook: "£250.70 a week. Go."
   - Reveal: rent plus energy plus food leaves £__.
   - Why: the April 2027 rate was just confirmed. Relatable for parents and grandparents.
2. **What if you kept £50,000 in savings outside an ISA after April?** USED (13 Dec 2026, G38)
   - Hook: "The Budget just put a new tax on your savings."
   - Reveal: you'd pay 24% of the interest in tax, compared with £0 in an ISA.
   - Why: a real 28 Oct Budget change that few people have noticed.
3. **What if petrol hit £3 a litre?** USED (22 Nov 2026)
   - Hook: "Fuel is up a third in a year…"
   - Reveal: what that does to a commute, and to food prices.
   - Why: CPI motor fuel is +33.2%.
5. **What if prices were still 2000 prices, but you earned today's pay?** (updated 5 Dec: Full Fact real changes since 2000: houses +250%, pints +150%, pay +110%, electricity +330%; open with "That viral post is wrong")
   - Hook: "Freddo 10p, pint £1.90…"
   - Reveal: the fact-checked version: pay rose about 110% (Full Fact).
   - Why: then-vs-now goes viral, and correcting the wrong numbers is the twist.
8. **What if you overpaid your mortgage by £200 a month?** USED (22 Nov 2026)
   - Hook: "Mortgage-free 8 years early?"
   - Reveal: interest saved, compared with investing the same £200.
   - Why: the POV "pay off your house" video got 244K.

### Added 28 Nov 2026
11. **What if mortgage rates hit 7%?** USED (29 Nov 2026) (G23) · Hook: "Rates went up last month… and again in December?" · Reveal: the monthly payment on a £200k, 25-year mortgage at 4%, 5.5% and 7%. · Why: housing and debt shocks are our two best TikToks (888 and 485 views); a 17 Dec hike is priced in; 2-year fixes are at 5.5–6%.
12. **What if UK house prices fell 10% next year?** USED (29 Nov 2026) (G25) (distinct from "halve") · Hook: "Prices are already falling." · Reveal: a 2025 buyer with a 10% deposit has £0 equity. · Why: Lloyds −1.2% year on year, the biggest fall since 2023; Rightmove −1.8% in a month.
13. **What if your 1.5% fix ended this month?** USED (13 Dec 2026, G32, as a 2021 5-year fix) (updated 5 Dec: average 2-year fix now 5.97%, a 3-year high, Moneyfacts 3 Dec) · Hook: "Your 2021 mortgage deal just ran out." · Reveal: the payment jump at 5.5%, a year at a time. · Why: payment-shock stories about your own home are our best-performing theme.
14. **What if you paid for Christmas with Buy Now Pay Later?** USED (13 Dec 2026, G33) · Hook: "14% of us will. 22% of Millennials." · Reveal: three "pay in 3"s stack into January, the 42-day month. · Why: IPA data; the debt-trap angle (G05 got 485).
15. **What if you took a 40-year mortgage instead of 25?** USED (29 Nov 2026) (G24) · Hook: "Lower payments. What's the catch?" · Reveal: the extra interest paid. · Why: affordability is squeezed by 5.5–6% rates; housing and debt combined.
16. **What if you rented forever instead of buying?** · Hook: "Two friends, same pay. One rents, one buys." · Reveal: the pot at 65 under realistic rent rises. · Why: ONS rents data; housing is our winner; it also pilots the two-character format.
20. **Two flatmates, same salary — Part 1** (series pilot) · Hook: "Same job. Same pay. £100K apart at 50." · Reveal: Part 1 shows only the first fork (rent vs buy, or car vs ISA), with "Part 2 tomorrow". · Why: Stickify's Part 2 got 429K; YouTube Shorts Series plays episodes in order; Sketchinance's long version flopped (828 views), so the short, numbered form is the test.

### Added 5 Dec 2026
22. **What if you split the bills by pay, not 50/50?** USED (13 Dec 2026, G36) (two-character) · Hook: "She earns £25K, he earns £50K. Who pays the rent?" · Reveal: what each has left under 50/50 vs proportional. · Why: @money.lied's animated couple budgeting got 620K (26 Nov); pilots our two-character format.
23. **What if you earned £100,000: the 60% tax trap** USED (13 Dec 2026, G34) · Hook: "A £10,000 pay rise. You keep £4,000." · Reveal: the personal allowance taper between £100K and £125,140 (check 2026-27 figures). · Why: shock-statement hooks win (Virlo 33%); @frank.vito5's UK tax rant 1,167× usual.
28. **What if you did the 1p-a-day challenge in 2027?** USED (20 Dec 2026, G50) · Hook: "1p on 1 Jan, 2p on 2 Jan…" · Reveal: £667.95 by 31 Dec, and the December crunch (£3.65 on the last day). · Why: new-year savings challenges are rising (@thesheetflow 268K, 2 Dec). Post 28 Dec–3 Jan.

### Added 12 Dec 2026
29. **What if UK energy bills were priced like Germany's or Poland's?** · Hook: "That viral post says Poles pay £165. It's wrong." · Reveal: the real household comparison, then what our £2,166 cap would be at their prices (find a proper household-price source, such as Eurostat, before scripting). · Why: Full Fact called the £2,350 vs £165 posts misleading on 8 Dec; the cap rises 26% on 1 Jan.
30. **What if you bought the average £297K home with 5% down vs 25%?** USED (13 Dec 2026, G35) · Hook: "Same house. One pays £__ more a month." · Reveal: the monthly and lifetime cost gap at today's LTV rates. · Why: Lloyds November average £297,055; housing is our best theme. Pairs with data idea 30.
32. **What if you'd maxed your ISA every year since 1999?** · Hook: "ISAs started in 1999. If you'd filled one every year…" · Reveal: total paid in vs the pot in cash vs stocks and shares (check the yearly limits). · Why: January ISA season; compounding videos are our core.
34. **What if a recession hit in 2027?** · Hook: "The economy just flatlined: 0.0% in October." · Reveal: what 2008–09 did to jobs, house prices and savings rates (ONS unemployment, Land Registry, BoE). · Why: ONS GDP 11 Dec; November GDP out 15 Jan.
35. **What if you missed the 31 January tax deadline?** USED (13 Dec 2026, G37) · Hook: "One day late: £100. Three months late: £__." · Reveal: the penalties stacking up (check gov.uk penalty rules). · Why: Self Assessment deadlines on 30 Dec and 31 Jan; practical search topic.
36. **What if you fixed for 5 years instead of 2?** USED (20 Dec 2026, G51) · Hook: "5.97% or 5.98%. Same rate, very different gamble." · Reveal: the 2- and 5-year paths if rates rise to 5% inflation vs fall back. · Why: Moneyfacts 3 Dec; BoE 17 Dec; mortgage shocks are our winner.

### Added 19 Dec 2026
37. **What if you'd invested your TV licence since 2000?** · Hook: "£180 a year for a licence. From 2028, every home pays £150." · Reveal: the yearly fees invested at an illustrative 5% vs cash; then who pays more and less under the levy (£100 tier). · Why: the BBC levy was the UK's top money story (vidIQ: 252K views in 12 hours, 18 Dec). Check the yearly licence fees on gov.uk.
38. **What if one vote had gone the other way?** · Hook: "The Bank of England held rates 5–4. One vote." · Reveal: at 4.25%, +£__ a month on a £200k tracker and +£__ a year on £10K saved; next decision 4 Feb. · Why: 17 Dec decision; mortgages are our winner.
39. **What if you saved 20% instead of the UK's 9%?** USED (20 Dec 2026, G48) (two-character) · Hook: "Average Brit saves £9 of every £100. Their twin saves £20." · Reveal: the gap after 10 and 30 years (illustration). · Why: ONS NRJS 9.0%; two-character format; January resolutions.
40. **What if inflation hits 4% and your savings earn 2.68%?** USED (20 Dec 2026, G46) · Hook: "The Bank says inflation peaks at 4% next year." · Reveal: £10K in easy access loses £__ in real terms in a year; the 1-year fix vs the 24% savings tax from April. · Why: BoE forecast (17 Dec); Moneyfacts easy access 2.68% (10 Dec; recheck).
41. **What if house prices rose 1% or fell 1% in 2027?** · Hook: "Rightmove says −1%. Nationwide says +1%." · Reveal: on £297,055 that's ±£2,970, and what each means for a buyer with a 10% deposit. · Why: both forecasts out this week; "the experts disagree" hook did well (G39 Lloyds vs Nationwide).
42. **What if you earned the UK median salary in America?** (UK vs USA pilot) · Hook: "£40,911 here. Over there?" · Reveal: take-home, rent, healthcare and petrol side by side. · Why: "UK vs USA" was Money Stories' best format. Find official US figures (BLS) before scripting.
43. **What if you paid for your kid's bus to college?** · Hook: "Free buses for 16–17s from April 2028." · Reveal: what a family spends on bus fares for two years of sixth form (find typical fares). · Why: gov.uk 17 Dec; parents' money; relatable.

## Money mindset ideas

1. **Average UK savings by age: where do you rank?** (updated 5 Dec: @frazfinance "Are you doing well for your age?" got 405.5K on TikTok, 78× usual; title it "Are you doing well for your age? (UK)")
   - Hook: "Most 30-year-olds have less than you think."
   - Reveal: the median is far below the mean.
   - Why: Damien's version got 831K.
   - Source to verify next run: ONS Wealth and Assets Survey.
4. **Your pay rise is worth 0.4%** USED (22 Nov 2026)
   - Hook: "You got a raise. You're not richer."
   - Reveal: real wages explained in 60 seconds.
   - Why: ONS, 17 Nov.
5. **Christmas costs 54% of a month's pay** USED (22 Nov 2026)
   - Hook: "The average family spends £1,681 on Christmas."
   - Reveal: "the January you" after Christmas.
   - Why: MoneySuperMarket figure; very seasonal.
   - Use by: 24 Dec.
7. **Signs you're doing better financially than you think** USED (13 Dec 2026, G43)
   - Hook: "If you do 3 of these, you're ahead of most Brits."
   - Reveal: the median salary is £40,911 (ONS ASHE).
   - Why: Damien's "Signs You're Doing Well Financially" got 1.2M.

### Added 28 Nov 2026
8. **Your Christmas at every salary level (£15K to £150K)** USED (29 Nov 2026) (G29) · Hook: "On £15K, Christmas looks like this…" · Reveal: £647 is a different share of pay at each level. · Why: Dark Ledger's "Your Life at Every Salary Level" got 300K and "Every Level of Wealth" 1.1M. Use by 24 Dec.
12. **POV: You chose being rich over looking rich** USED (29 Nov 2026) (G31) · Hook: "Same street. One has the new car." · Reveal: the PCP payments over 10 years vs an ISA. · Why: POV Finance's "Chose Wealth Over Looking Rich" got 369K.
14. **The January you: 29% take over a month to recover from Christmas** USED (20 Dec 2026, G58) · Hook: "It's not the 25th that hurts. It's 31 Jan." · Reveal: £647 against the 42-day month. · Why: Confused.com data; post in the first week of January.

### Added 5 Dec 2026
15. **Once you understand inflation, you'll never leave savings at 1% again** · Hook: "Your bank is quietly taking £__ from you." · Reveal: real return at 1.16% vs 3.6% CPI. · Why: the "Once you understand X, you can't be fooled" title pattern (LITTLE BIT BETTER 1.1M, 48×; PENNY 267K).
16. **Explained Like You're 5: why your mortgage goes up when prices go up** (ELI5 series pilot) · Hook: "Stick figure buys a bun. Then everyone wants buns." · Reveal: inflation → Bank Rate → your 5.97% fix. · Why: PENNY's ELI5 series (117K); named series build follow-through.
17. **The 2027 money reset: 3 numbers to know before 1 January** USED (13 Dec 2026, G45, as 4 numbers) · Hook: "Three things change your money in 2027." · Reveal: energy cap £2,166, minimum wage £13.21 from April, personal allowance frozen to 2031. · Why: new-year framing is starting to appear in finance TikTok; all sourced. Use by 10 Jan.
### Added 12 Dec 2026
21. **Are you paid well for your age? (UK)** · Hook: "The average 25-year-old earns £__." · Reveal: median pay by age band; the peak age. · Why: @frazfinance's "doing well for your age" got 405K (78×); different from Mindset 1, which covers savings. · Source: ONS ASHE 2026 Table 6 (by age).
23. **Locked in for 2027: the no-spend January maths** · Hook: on the "locked in" Huss Huss Huss trend: "31 days. No takeaways. No coffees." · Reveal: what the average household saves (ONS Family Spending) and that amount in a 4.59% bond. · Why: "Huss Huss Huss" is rising for "locked in" clips. Post 1–5 Jan.
24. **£1 a day for a year: your bank vs an ISA** USED (13 Dec 2026, G40) · Hook: "£365. Boring. Now do it for 20 years." · Reveal: 20 years at easy access 2.68% vs a 4.59% fix vs 7% invested (illustration). · Why: tiny-habit compounding is our core.

### Added 19 Dec 2026
27. **Brits save £9 of every £100. Are you above or below?** · Hook: "Most people save less than a tenner in every £100." · Reveal: ONS saving ratio 9.0%, and three ways to get to 10% without feeling it. · Why: "where do you rank" is the top pattern; mindset videos got our best like rates this week (G43 11.5%).
28. **You're not behind: a home cost 4 years of pay in 1997. Now it's 7.7.** USED (20 Dec 2026, G57, as 7.6x without the 1997 figure) · Hook: "If you're 30 and renting, read this." · Reveal: ONS ratio 1997 vs now (check the 1997 value), so "behind" is the maths, not you. · Why: identity + housing; The Broke Brain's mindset angle.
29. **The £37 a month you need to find from January** · Hook: "Your energy bill goes up £443 on 1 Jan." · Reveal: £443 ÷ 12 ≈ £37; one swap that covers it; the £100 payment covers about 23%. · Why: cap rise lands 1 Jan; practical mindset.
30. **The Boxing Day sale trap: "saving" £50 by spending £150** USED (20 Dec 2026, G55) · Hook: "Brits will spend £3.56bn this weekend alone." · Reveal: the spent-to-save maths, and what the same £150 is worth in a year at 4.59%. · Why: VoucherCodes panic-weekend forecast; post 24–27 Dec.
31. **You got a pay rise and you're 77p a week poorer** · Hook: "Pay up 3.4%. You're worse off." · Reveal: real regular pay −£0.77 a week (−£3.28 in the private sector). · Why: Work Foundation 15 Dec; different from G10 (that was +0.2% real).
32. **2026: the year in your money (month by month)** · Hook: "January: petrol __p. November: record fall." · Reveal: the year's biggest riser and faller. · Why: TikTok's "2026 trends" recap is searchable and has no money category (WERSM 5 Dec). Use by 3 Jan. (Replaces old Mindset 25.)

## Trending ideas

1. **Energy price cap: what January's bill means for you** USED (29 Nov 2026) (G26) (use by 5 Jan; updated 28 Nov)
   - Hook: "Your heating bill just jumped £443."
   - Reveal: £1,723 to £2,166 a year (+26%), about £37 a month more; electricity 26.32p to 32.69p/kWh, gas 7.97p to 10.96p. Then: "what if you'd fixed?"
   - Why: Ofgem announced on 25 Nov (per news reports; check Ofgem's page before scripting). It starts 1 Jan and is the third rise in a row.
2. **£235 every Black Friday since 2010, invested instead** USED (22 Nov 2026) (use by 30 Nov)
   - Hook: "The average shopper spends £235 this week."
   - Reveal: the pot today.
   - Why: PwC forecasts £6.6bn of spending, the highest since 2022.
4. **The long wait: November payday to January** USED (22 Nov 2026) (use by 30 Nov)
   - Hook: "Paid early in December? Your money has to last about 40 days."
   - Reveal: daily budget maths.
   - Why: most people are paid on the last working day (30 Nov), and December pay often comes early.
5. **Will the Bank of England raise rates again on 17 Dec?** USED (13 Dec 2026, G42) (use by 18 Dec; updated 12 Dec: views now split. Breeden says a rise is "in play but not assured"; Aberdeen and Schroders lean towards a hold, Quilter towards a rise. Script both outcomes. Includes the old Trending 13: what +0.25% costs on a £200k tracker and pays on £10K saved)
   - Hook: "Rates went UP last month…"
   - Reveal: what +0.25% costs on a £200k mortgage, and what it pays a saver.
   - Why: Bank Rate is 4% after the first rise in 3+ years.
6. **Petrol vs food: November inflation** USED (29 Nov 2026) (G27, with the October figures) (use by 20 Dec)
   - Hook: "Petrol is up a third, food is barely moving."
   - Reveal: the new CPI figure on 16 Dec.
   - Why: CPI is the monthly news peg.
8. **The £100 council tax payment: who gets it and what it buys** USED (20 Dec 2026, G59) (use by 31 Jan; updated 12 Dec: payments start Mon 4 Jan in England, about 20M band A–D households, about 13M paid automatically; letters from mid-Dec to non-Direct-Debit payers, bank details due by 1 Mar (MSE, IBTimes))
   - Hook: "Free £100 from January?"
   - Reveal: bands A–D only, paid by councils from January, against a £443 cap rise (so £100 covers about 23% of it). Updated 28 Nov.
   - Why: Budget measure, paid from January 2027.

### Added 28 Nov 2026
11. **The £10 Christmas Bonus has been £10 since 1972** USED (29 Nov 2026) (G28) (use by 13 Dec) · Hook: "Pensioners get £10 for Christmas. Since 1972." · Reveal: worth about £__ today in 1972 money (CPI). · Why: the qualifying week is 7–13 Dec; check the details on gov.uk before scripting.
16. **New student loans from 1 January: a 40-year debt** USED (20 Dec 2026, G47) (use by 10 Jan) · Hook: "Starting a course in January? New loan rules." · Reveal: £25K repayment threshold, written off after 40 years; the total repaid on an average salary. · Why: the Lifelong Learning Entitlement starts 1 Jan 2027 (gov.uk).

### Added 5 Dec 2026
20. **The 30 December tax deadline nobody knows** (use by 30 Dec) · Hook: "File by 30 Dec or pay it all in one go." · Reveal: paying through your tax code if you owe less than £3,000 (check the limit on gov.uk). · Why: practical search topic; gov.uk deadline.
21. **Petrol's record fall: 16.2p in a month** USED (13 Dec 2026, G41) (use by 24 Dec; updated 12 Dec) · Hook: "Christmas came early at the pump?" · Update: RAC says petrol fell a record 16.2p in November (171.89p to 155.69p; 55-litre fill-up £85.63, −£8.91), about 150.2p petrol and 183.7p diesel on 12 Dec (PetrolPrices). Post before the 19–23 Dec getaway. · Reveal: what a 55-litre tank saves vs the October record. · Why: PetrolPrices 5 Dec; follows our fuel videos (D12, G17).

### Added 12 Dec 2026
25. **House prices just rose for the first time since June** USED (13 Dec 2026, G39) (use by 16 Dec) · Hook: "+0.2%. Is the fall over?" · Reveal: Lloyds November: +0.2% on the month, −0.7% on the year, £297,055; Northern Ireland +5.3%, London −2.8% (ITV, 7 Dec). Add Rightmove December (about 14 Dec). · Why: housing is our best theme; replaces the expired Lloyds idea.
26. **That viral energy post is wrong: UK vs Europe bills** (use by 31 Dec) · Hook: "£2,350 here vs £165 in Poland? Full Fact says no." · Reveal: the real figures, then the 26% rise on 1 Jan. · Why: Full Fact 8 Dec; pilots 5 Dec recommendation 3 (fact-check format).
27. **Savings rates hit a 2-year high: where your £10K should sit** (use by 31 Dec) · Hook: "Easy access 2.68%. A 1-year fix 4.59%." · Reveal: £10K for a year in each (£268 vs £459), then the 24% savings tax from April. · Why: Moneyfacts 10 Dec; ISA season starts in January.
28. **The Christmas shrinkflation tub** USED (13 Dec 2026, G44) (use by 24 Dec) · Hook: "Your Celebrations tub used to be 750g." · Reveal: 500g now; Christmas dinner £99.59, up 54% in 10 years; turkey £53.06 (Action for Children). · Why: then-vs-now keeps going viral; sourced.
29. **Your gym membership, per visit** (use by 15 Jan) · Hook: "David Lloyd just put fees up 25%." · Reveal: the cost per visit if you go 4 times a month vs 12 (find a typical fee). · Why: MSE 8 Dec; January gym resolutions.
30. **Paid early for Christmas: the long wait to January** (use by 24 Dec) · Hook: "Benefits paid on 24 Dec. Next payment __." · Reveal: the daily budget across the gap (check gov.uk payment dates; the source is third-party). · Why: G18 ("42-day month") covered wages; this covers benefits and pensions.
31. **Your investment platform got hacked: is your money safe?** (use by 24 Dec) · Hook: "Hargreaves Lansdown hit by a cyber attack." · Reveal: what FSCS protects and up to what limit (check the current limit) vs what a data breach actually risks. · Why: MSE 11 Dec; millions of UK investors are on one platform.

### Added 19 Dec 2026
32. **Rates held 5–4: one vote from a rise** (use by 10 Jan) · Hook: "Four out of nine wanted your mortgage to go up." · Reveal: held at 4.00%; inflation seen peaking at 4% mid-2027; next decision 4 Feb. · Why: BoE 17 Dec (ITV); our best theme.
33. **The TV licence is going: £150 for every home from 2028** USED (20 Dec 2026, G53) (use by 3 Jan) · Hook: "Don't have a TV? You'll pay anyway." · Reveal: £180 → £150 for 23M payers (−£30), £100 tier, and who starts paying. · Why: vidIQ UK trending 252K in 12 hours (18 Dec); Al Jazeera 17 Dec.
34. **60p a mile: the rail fare cap** USED (20 Dec 2026, G54) (use by 3 Jan) · Hook: "Brighton to Manchester, £97 cheaper." · Reveal: how the cap works on long-distance anytime tickets, from 2027. · Why: PM's plan, gov.uk 17 Dec.
35. **Asking prices just fell £10,479 in a month** (use by 6 Jan) · Hook: "Christmas bargain for buyers?" · Reveal: Rightmove £353,791 (−2.9%); December dips are normal, so compare with last December (−1.2%). · Why: Rightmove 14 Dec; housing wins.
37. **GTA VI moved the UK economy** (use by 28 Dec) · Hook: "One video game boosted UK retail sales." · Reveal: November sales +0.3% vs −0.3% expected, thanks to Black Friday and GTA VI. · Why: ONS 18 Dec; a fun, shareable angle.
38. **Price cap day: do this before 1 January** (use by 1 Jan) · Hook: "Your energy goes up 26% at midnight." · Reveal: take a meter reading on 31 Dec; £1,723 → £2,166; the £100 payment from 4 Jan. · Why: Ofgem; practical, saveable.
39. **Britain borrowed £__ in November** (use by 31 Dec; post 22 Dec) · Hook: "The country's credit card bill for one month." · Reveal: ONS public sector finances 22 Dec, per household. · Why: pairs with D17 (debt since 1993).
40. **Petrol below 150p: the lowest since March** (use by 3 Jan) · Hook: "Filling up just got cheaper again." · Reveal: RAC 149.39p petrol, 182.99p diesel (14 Dec); motor fuel −3.7% in a month (CPI). · Why: getaway week; G41 follow-up with new figures.
