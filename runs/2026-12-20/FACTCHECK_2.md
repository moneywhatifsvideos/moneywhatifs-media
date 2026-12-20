# FACTCHECK_2: re-check after fixes (20 Dec 2026)

Method: I re-read every listed spec (lines, els, footnote, thumbnail, after pages, events) and the matching posts.json caption, and recomputed every changed number in Python. All of these are correct:
- G46: 9,915 / −85 / −123 / 360
- G47: 1,606 / 1,287 / +319 / 107 a month / 2,250
- G48: 25,916 / 58,900 / 122,153 / 277,620 / 155,467 / 80,640 / £7.36
- G49: 686.92 / 494.58 / 9.51 / 6,069
- G52: 2.595% a month / 11.11 / 23 months / 573 / 145 / 10.61 / 17.5 months, so "at least 18 months"
- G53: 41p / 12.50 / 30
- G57: 76%
- G59: 22.6%, so "about 23%" / 16.9 days, so "17"
- D21: 543 / 424
- D23: ×4.04 / ×2.79 (1988–2025)
- D24: −88% / +173%
- D27: ×2.43 / ×2.39 / £57
- D22: 512 / 168 / ×3.05 / 2.0×

**Web check: not done.** Both WebSearch calls failed because the shared search budget had run out. Direct WebFetch of gov.uk/income-tax-rates and gov.uk/national-insurance-rates-letters failed too: the permission requests timed out. The only support is a previous run's notes (runs/2026-12-13/FACTS_A.md §8). They cite gov.uk/income-tax-rates (2026-27: basic rate 20%, £12,571–£50,270) and gov.uk "rates-and-thresholds-for-employers-2026-to-2027" (employee Class 1 NI 8%, updated 1 Dec 2026). Someone still needs to confirm both on gov.uk. No fix added a new factual claim that needed the web.

## PASS
- **G47, G52, G54, G56, G57, G59:** every earlier problem is fixed, and voice, screen and caption agree.
- **D21:** after page £543 / £424 (Nov 2026), "1987 TO 2025" label, "FARES +10.4%", 60p tag removed. The caption matches.
- **D24:** quality-adjusted, "IN 2025", "Stationery & cards*", sweets relabelled. The caption matches.
- **D25:** CZMP is now in the footnote.
- **D27:** "2000 TO OCT 2026 ×2.43 vs ×2.39", "(annual avg)" events in the order 2000 then 2012, "incl. public banks". The caption says "about 2.4 times".

## Problems

**G46: PASS on screen. The caption is wrong.** The spoken line was fixed, but the caption still says "£10,000 … earned £272 this year". That is the problem from the first check (2.72% is today's rate, not what was paid all year).
Fix the caption: "At today's average easy access rate of 2.72%, £10,000 earns £272 in a year. Prices are rising 3.6%, so it buys less 🏦"

**G48: PASS on screen. The caption is wrong.** The caption still says "Brits save about £8.80 of every £100". That is the wording S1 was fixed to avoid.
Fix: "UK households save about £8.80 of every £100 of income, including pensions."

**G49: the tax-year label is wrong.** S1 has `from` 12.71 and the footnote says "age 21+", so both earlier fixes are in. But the scenario is £13.21 from April 2027, which is the **2027-28** tax year, while the footnote and caption say "2026-27 rates". Per FACTS_A, Budget 2026 made no change to the headline rates, so the numbers stand.
Fix the footnote and the caption: "Basic-rate tax 20% and employee NI 8% (England; 2026-27 rates, no change announced for 2027-28)". Also confirm 20% and 8% on gov.uk (see above).

**G53: PASS, with one optional change.** The thumbnail "TV LICENCE ENDS" still states a plan as fact.
Suggested: "TV LICENCE TO END". Optional: drop the "£150 levy" tag, to match the title fix.

**D22: partly fixed.**
1. The page still says "FINANCE & BUSINESS". Change it to **"FINANCE & BUSINESS SERVICES"** (size about 62 so it fits). Change the bar label to match ("Finance & business services").
2. The on-screen footnote doesn't have the date note (the caption does). Append "Annual avgs 2000–2025; end figures Oct 2026."

Everything else in D22 is fixed: GB, the title, "broad sectors" and "public excl. financial services" are in the caption, and "Distribution & hospitality" is OK.

**D23: partly fixed.**
1. The page is relabelled "1988 TO 2025" and the thumbnail now says "UK RENTS". But the thumbnail "×4.0 SINCE 1988" implies "to now", and to Nov 2026 it is ×4.26.
   Fix: thumbnail "×4.3" (139.7/32.8 = 4.26), or add the grey line "1988–2025".
2. The caption "Rents have gone up 4 times… Prices overall: 2.8 times" is ambiguous and is the 2025 figure.
   Fix: "Rents were 4 times higher in 2025 than in 1988. Prices overall: 2.8 times."
3. Optional, still not done: add "pre-1996 estimated" to the footnote.

## Summary
- **PASS:** G47, G52, G54, G56, G57, G59, D21, D24, D25, D27. G53 also passes, with one optional thumbnail change.
- **Caption fixes only:** G46, G48.
- **FIX:** G49 (tax-year label, plus gov.uk still to confirm), D22 (finance label, footnote), D23 (thumbnail, caption).
