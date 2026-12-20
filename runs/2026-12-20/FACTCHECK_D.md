# Fact-check D21–D27 (20 Dec 2026)

Method: I re-fetched every series page used (ONS, releases 15/16 Dec 2026) and compared the annual tables with the spec values. I then recomputed every rebased series and every number on the after pages, events, thumbnails, titles and captions in Python.

**Source match:** all values I checked match ONS exactly. That is 400+ values. Checked in full:
- D21: DOCW and CHAW, 1987–2025, plus Sep–Nov 2026.
- D22: K5C4, K5CD, K5CA, KAB9, KAD8 and K5CG, 2000–2025, plus Aug–Oct 2026.
- D23: D7CE and D7BT, 1988–2025, plus Nov 2025 and Oct/Nov 2026.
- D24: D7DC, D7BT, D7FM, D7CA, D7FF and D7EN, 1996–2025.
- D25: CZOH, CZNT, CZNU, CZNN and CZMP. All the annual values match. The pages confirm the series stop in Jan 2025 (eggs in Jan 2022).
- D26: D7C5, D7BW, D7BV, D7C3 and D7BT, 1988–2025.
- D27: KAJ5 and KAJ2, 2000–2025, plus Aug–Oct 2026.

**Series titles:** every series ID matches the title it is claimed to be.

**Rebasing:** every rebased series in D23, D24 and D26 recomputes exactly (within 0.05). For D26 I recomputed the other six divisions from the values in the source notes.

**Derived claims that check out:**
- D21: 28 of 38 years; 1991 +10.4% / +5.9%; 2009 +5.3% / −0.5%; 2022 +11.6% / +5.5%; ×5.38 and ×3.95 for 1987→2025.
- D22: £512 gap; £168 gap; 2.0×; gap ×3.05.
- D23: 26 of 37 years; 1991 +11.6% (the largest); 2024 +7.2% / +2.6%; last 12 months +4.1% / +3.6%.
- D24: £12, £64 and £273; −88% and +173%.
- D25: ×3.18, ×3.79, 167p and ×11.08.
- D26: £1,170, £60 and £279; clothing is the only one that fell.
- D27: widest gap £60 (2012), narrowest £18 (2000), Oct 2026 gap £57.

No invented points found.

---

## D21 Train fares vs prices — FIX
1. **The after pages and the caption say "today" but use 2025 averages, while the chart ends at Nov 2026.**
   - The subtitle says "£100 in Jan 1987". The index is Jan 1987 = 100, so in Nov 2026 that £100 is £543 for fares and **£424 for prices**.
   - The page says "£538 vs £395 in the shops" and the caption says prices are "about £395" today. Prices are understated by about 7%.
   - Fix option A: change the after pages to "SAME £100 (JAN 1987) → £543 / VS £424 IN THE SHOPS (NOV 2026)" and "PRICES ×4.24".
   - Fix option B: label the pages "1987→2025". Then use £542 vs £403 (Jan 1987 base), or keep ×5.38 / ×3.95 and say "1987 average".
   - Either way, change the caption "today" to "in 2025", or use £543 / £424.
2. Event "1991: +10.4%" has no subject. Change it to "1991: FARES +10.4%".
3. The tag "60p a mile cap" is not about this video and is not supported by it. Remove it.

## D22 Pay by industry — FIX
1. "UK average" is KAB9, which covers **Great Britain**. Rename it "GB average" (or "Whole economy") on the bar and on the "UK AVERAGE £762" page. Also change "UK" to "GB" in the title, or add GB to the title.
2. "Finance & business" / "FINANCE £1,022" is K5C4, **Finance and business services**. That also covers real estate, professional services and admin/support. Change the page to "FINANCE & BUSINESS SERVICES". Change the caption from "Finance pays…" to "Finance & business services pay…".
3. "Retail, hotels & food" is K5CG, **Distribution, hotels & restaurants**. That includes wholesale and motor trades. Rename it "Shops, wholesale, hotels & restaurants" (or "Distribution, hotels & restaurants") on the bar and the "BOTTOM" page.
4. The title "Which industry pays the most?" implies all industries. The chart has only 3 broad sectors plus distribution and public. The detailed industries (finance & insurance, energy, mining, ICT) are excluded, so "Finance is top" is only true among these sectors. Add "(broad sectors)" to the footnote, or reframe the title.
5. "Public sector" is KAD8, which **excludes financial services**. Add this to the footnote.
6. The bars are 2025 annual averages, the end pages are Oct 2026 single month, and the thumbnail says "2000 TO 2025". Add "Annual averages 2000–2025; end figures Oct 2026" to the footnote.

## D23 Rents vs prices — FIX
1. "RENTS SINCE 1988 ×4.04 / PRICES ×2.79" is 1988→2025 annual. The chart's last point (Nov 2026) is £426 / £291, which is **×4.26 / ×2.91**. Either label the page "1988–2025" or use ×4.26 / ×2.91. Same for the thumbnail (×4.0 vs ×4.3).
2. The thumbnail says "YOUR RENT". D7CE covers all tenants, including social tenants and existing lets, not new private lets. Change it to "RENTS" (the footnote already says "All tenants").
3. (Optional) The CPI figures before 1996 are ONS modelled back-series estimates. Add "pre-1996 estimated" to the footnote.

## D24 Christmas prices — FIX (wording)
1. D7EN and D7FF are **quality-adjusted** indices. "£100 of TVs in 1996 costs £12" is like-for-like quality, not the cash price of a typical TV. Add "quality-adjusted (like-for-like)" to the footnote and caption. In the caption, change "today" to "in 2025".
2. "Cards & wrapping*" (D7FM) is misc printed matter, stationery & drawing materials. The asterisk note helps, but "Stationery & cards*" is more accurate.
3. "Chocolate & sweets" (D7DC) also includes sugar, jam, honey and syrups. Add this to the footnote, e.g. "Sugar, jam, chocolate & confectionery".

## D25 Shopping basket — FIX (minor)
1. The footnote lists CZOH, CZNT, CZNU and CZNN, but the after page uses cigarettes (**CZMP**). Add CZMP to the footnote.
2. Otherwise accurate. Every number recomputes, the end dates are disclosed, and the eggs end-point is flagged in the video.

## D26 What got most expensive — PASS with minor notes
1. Optional: the footnote range "D7BT–D7C6" implicitly includes D7BX (housing). Write it as "D7BT, D7BU–BW, D7BY–C6".
2. Optional: say pre-1996 values are estimates. Label "Furniture" as "Furniture & household goods" and "Leisure" as "Recreation & culture".
3. "Only one got cheaper" is true among the divisions shown, and housing (not shown) rose.

## D27 Public vs private pay — FIX
1. "BOTH SINCE 2000 ×2.28 vs ×2.29" uses 2025 annual. It sits right after the Oct 2026 pages (£756 / £699). From 2000 to Oct 2026 it is **×2.43 public vs ×2.39 private**, which reverses which grew faster.
   - Fix: "2000→OCT 2026: ×2.43 vs ×2.39", or label the page "2000–2025".
   - Caption: change "about 2.3 times" to "about 2.4 times", or say "to 2025".
2. The events (widest £60 in 2012, narrowest £18 in 2000) are annual averages. Add "(annual avg)" to the sub-label. Make sure the engine shows the 2000 event before the 2012 one: the spec lists 2012 first.
3. KAJ5 includes public-sector financial services (nationalised banks after 2008). Add "incl. public financial corporations" to the footnote. KAK6 differs by at most £8.

**Summary:** PASS: D26 (minor optional tweaks). FIX: D21, D22, D23, D24, D25, D27. None of the data is wrong. The main problem, in D21, D23 and D27, is that end cards using 2025 annual figures are presented as "now/today" next to Nov/Oct 2026 points. In D27 that reverses the comparison. The rest is labels (D22, D24) and footnote gaps (D22, D25).
