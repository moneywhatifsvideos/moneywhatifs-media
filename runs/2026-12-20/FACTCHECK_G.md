# FACTCHECK_G: G46–G59 (independent check, 20 Dec 2026)

## Method
- I recomputed all the maths in Python. Mortgages use standard monthly amortisation. For the card, interest is charged monthly at the rate equivalent to 36% APR (2.595% a month) with no fees. Savings growth compounds monthly from 4% a year.
- I checked the facts against these sources: gov.uk (BBC charter factsheet and press release of 16 Dec; the PM's rail plan of 17 Dec; the £100 Household Energy Payment factsheet, updated 16 Dec; the LLE pages; the LPC £13.21 release), the BoE December 2026 MPS, Moneyfacts (16 and 17 Dec 2026; 23 Jun 2026), ONS (CPI 3.6% and RPI 4.5% for Nov 2026; saving ratio Q2 2026; affordability 2025; DOCW 1987 100.6 → 2025 541.7 = ×5.38; CHAW 101.9 → 402.7 = ×3.95), the Ofgem summary PDF (£1,723 → £2,166 Direct Debit), PwC (7 Dec 2026, £428), the Confused.com press release (14 Jan 2026), Retail Times on G2A (30 Nov 2026), and BM Magazine on Barclays (£253 "plans to spend", 26 Dec 2025).
- **Not checked on the web:** the 2026-27 basic-rate tax (20%) and employee NI (8%). The search budget ran out before I got to them. Both match the long-standing rates, but someone should confirm them on gov.uk. The ofgem.gov.uk consumer page was also blocked, but the Ofgem PDF confirmed the cap figures.
- **Cash ISA:** gov.uk still plans the £12k limit for under-65s from 6 Apr 2027. No G spec relies on it. OK.
- No spec makes a claim about a private person or recommends an investment. None portrays a named company negatively. Every video that shows returns or debt (G46, G47, G48, G49, G51, G52) says "Not financial advice."

## G46: savings vs inflation
The figures check out: 2.72% and 3.6%, and the BoE's "around 4% by the middle of next year".
1. The "poorer" figure doesn't match the "what it buys" figure. £10,272 ÷ 1.036 = £9,915, which is £85 poorer, not £88. Fix S0: "You're still eighty-five pounds poorer.", with the counter from/to **85**.
2. S6 has the same problem. £10,272 ÷ 1.04 = £9,877. Fix: "...loses you one hundred and twenty-three pounds of spending power in a year." Counter to **123**.
3. 2.72% is today's average, not the rate paid all year. Fix S0's first sentence: "At today's average rate, ten thousand pounds earns two hundred and seventy-two pounds in a year."

## G47: Lifelong Learning Entitlement
These check out: £39,160 (about 4 years of study), Plan 5, 9% over £25,000, the 40-year write-off, and interest at RPI.
1. **Wrong rate.** gov.uk says "You'll currently be charged 4.1% interest". Using November RPI (4.5%) overstates it. Fix S4: "But interest is linked to R P I. Right now it's four point one percent. On the full loan, that's one thousand six hundred and six pounds a year." Bar to **1606**, caps "gov.uk · current rate 4.1%".
2. S5: "...the debt would still grow by about three hundred and nineteen pounds in the first year." Counter to **319**.
3. Footnote: replace "Interest is RPI; 4.5% (ONS RPI, Nov 2026) used as an illustration" with "Interest is RPI-linked; current rate 4.1% (gov.uk, Dec 2026), assumes the full amount is borrowed." Make the same change in the posts.json description.
4. I couldn't verify the "any age" card (the eligibility page wasn't fetched). Change the label to **"adults"**.
5. Optional: "works more like a tax" is common MSE-style phrasing. Consider "For many people, it works more like a share of earnings than a normal loan."

## G48: save 20% not 8.8%
All the numbers are correct (£25,916 / £58,900; £122,153 / £277,620; gap £155,467; £80,640 paid in; £7.36 a day).
1. The ONS ratio is saving as a share of gross disposable income *plus pension accumulations*, not "every £100 they have". Fix S1: "According to the O N S, households save about eight pounds eighty of every hundred pounds of income, including pensions."
2. Add to the footnote: "ONS ratio includes pension saving; applied to take-home pay as an illustration."

## G49: one extra hour
The maths checks out: £686.92 gross, £494.58 net, £9.51 a week, £6,069. £13.21 from April 2027 for workers aged 21+ is verified.
1. The S1 counter starts at £12.00, but the current NLW is £12.71. Set `"from": 12.71`.
2. Footnote: change "National Living Wage from April 2027" to "National Living Wage, age 21+, from April 2027". Confirm 20%/8% on gov.uk (not web-checked).

## G50: 1p a day
**PASS.** £667.95, January £4.96, £164.71 by 30 June, £503.24 for July to December, December £108.50, and £3.65 on day 365 are all correct.

## G51: 2- or 5-year fix
**PASS.** 5.97% and 5.98% are verified. £1,285 / £1,286, £192,628 owed, £1,122 (−£5,927 over 36 months), £1,406 (+£4,315) and the +£120 a month jump are all correct.

## G52: Christmas on a 36% card
These are verified: 36.0% APR and the 2.48% fee (Moneyfacts, 23 Jun 2026, "highest level in 20 years"), and PwC's £428. The maths is correct: £11.11 interest in month 1, 23 months, £573 repaid, £145 interest, £10.61 fee.
1. S0 is wrong. Payments from Jan 2027 end in Nov 2028, before "the Christmas after next". Fix: "...pay twenty-five pounds a month, and you'll still be paying for it next Christmas."
2. The S6 caveat needs a number. At £25 a month, clearing the balance takes 18 months. Fix: "...If the zero percent lasts at least eighteen months."
3. Add to the footnote: "Interest at the monthly rate equivalent to 36.0% APR; no fees or new spending."

## G53: TV licence to £150
These are verified: £150 (£12.50 a month), the £100 basic tier under consultation (including an under-25s offer), 80% of households and 23 million payers, a saving of at least £30, existing concessions staying, and the Charter from 1 Jan 2028.
1. **Inaccurate.** S6 says "If you only stream or watch on your phone, you could pay for the first time". Watching live TV or iPlayer on a phone already needs a licence. Fix: "If you only watch Netflix or YouTube, never live TV or iPlayer, you could pay for the first time."
2. S7 overstates. "Nothing changes on your bill until 2028" ignores the usual April uprating, and collection details are "to be set out in due course". Fix: "Existing concessions stay, and the details aren't final yet. Until the new system starts, the current TV licence carries on."
3. The thumbnail "£150 FOR EVERY HOME" ignores the basic tier and concessions. Fix: **"£150 FOR MOST HOMES"**.
4. The title's "The £150 Levy" echoes press headlines (MoneyWeek: "£150 levy"), not the official name. Fix the title to "No TV? From 2028 You May Still Pay £150 for the BBC 📺💷".
5. Caption: "is being replaced" should be "is set to be replaced, under government plans,".

## G54: 60p-a-mile rail cap
These are verified: the 60p cap on long-distance anytime tickets, "day one of Great British Railways next year", Brighton–Manchester −£97, Oxford–Newcastle −£54, London–Bristol halved, 5 million journeys, and ×5.38 vs ×3.95.
1. S4 overstates. The cap covers only long-distance anytime tickets and no distance rule was published. Fix: "Simple maths. A one hundred mile long-distance anytime ticket would be capped at sixty pounds. Two hundred miles, one hundred and twenty."
2. S0 says "is about to get", but no start date has been given. Fix: "A last-minute anytime single from Brighton to Manchester will get ninety-seven pounds cheaper, the government says." Pill: "anytime single".
3. S1 wording: replace "have risen five point four times over" with "are five point four times higher".

## G55: Boxing Day sale trap
**PASS.** Barclays' £253 "plans to spend" (2025) is verified, from a secondary source (BM Magazine). £2,530 is correct.

## G56: 75m unwanted gifts
The figures are verified: 46%, 75m, 63% vs 29%, and 17% "of those affected" (G2A via Retail Times; n=2,000 per IT Brief).
1. S5 overstates. Fix: "Returning usually needs a gift receipt, and many shops give you longer over Christmas. But every shop sets its own rules."

## G57: 7.6× pay
These are verified: £300,000, £39,300, 7.6, Wales 6.0, 76% and 5 years.
1. The thumbnail "7.6x YOUR PAY" overstates. Fix: **"7.6x TYPICAL PAY"**.

## G58: the January you
**PASS.** 55% and 29% (Confused.com/OnePoll) and PwC's £428 are verified. £35.67 a month and about £8 a week are correct.

## G59: £100 energy payment
These are verified: bands A–D, main homes, over 20m households, payments from 4 Jan, automatic for Direct Debit payers, "GOV ENERGY PAYMENT", bank details by 1 Mar or a council tax credit, the £100m discretionary fund, and Ofgem's £1,723 → £2,166 (+£443, 23%, 17 days).
1. The title says "£100 Off Your Energy", but the money is paid to your bank or council tax account. Fix: "£100 Towards Energy From 4 January: Are You Getting It? ⚡".
2. £2,166 is an annualised quarterly cap. Fix S6: "The twist? From the first of January, the price cap is four hundred and forty-three pounds a year higher for a typical home. So the hundred pounds covers about twenty-three percent of a year at that level." Caps: "ofgem · jan–mar 2027, annual rate".
