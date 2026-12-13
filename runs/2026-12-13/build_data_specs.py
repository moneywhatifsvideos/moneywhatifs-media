"""Builds data specs D14-D20 (week of 14 Dec 2026) from the sourced JSON in ~/media/data. Only real points; facts computed here."""
import json, os
DATA = os.path.expanduser("~/media/data"); OUT = os.path.expanduser("~/media/engine/specs")
ld = lambda f: json.load(open(f"{DATA}/{f}.json"))
def ym(k):
    y, m = k.split("-")[:2]; return round(int(y) + (int(m) - 0.5) / 12, 3)
def yq(k):  # '1973-Q3' -> mid-quarter
    y, q = k.split("-Q"); return round(int(y) + (int(q) - 0.5) / 4, 3)
def after_pages(race_end, pages, gap=4.6):
    return [{"at": round(race_end + 0.6 + i * gap, 2), "y": 640, "items": p} for i, p in enumerate(pages)]
def P(a, b, c, ca="grey", cb="yellow", cc="white", sa=60, sb=110, sc=70):
    return [{"text": a, "color": ca, "size": sa}, {"text": b, "color": cb, "size": sb}, {"text": c, "color": cc, "size": sc}]
facts = {}
def write(code, name, title, banner, hl, footnote, thumb, scene):
    lead = scene["lead"]; dur = lead + (scene["x1"] - scene["x0"]) * scene["spy"] + scene["tail"]
    d = {"slug": f"TheMoneyWhatIfs_{code}_{name}", "kind": "data", "light": True, "footnote_y": 1640, "title": title,
         "banner": {"text": banner, "highlight": hl}, "footnote": footnote, "thumbnail": {"lines": thumb}, "scenes": [scene]}
    json.dump(d, open(f"{OUT}/{code}_{name}.json", "w"), indent=1, ensure_ascii=False)
    print(code, name, "planned length", round(dur, 1), "footnote chars", len(footnote))
RED, BLUE, GOLD, GREEN, DARK = [225, 40, 70], [40, 80, 220], [240, 160, 20], [40, 160, 80], [30, 30, 40]

# ---------- D14 energy price cap ----------
e = ld("D14_energy_price_cap_since_2019"); cap = e["series"]["Cap_DD_dual_fuel_GBP_TDCV_in_force"]; epg = e["series"]["Energy_Price_Guarantee_typical_GBP"]
keys = list(cap); xs, ys = [], []
for i, k in enumerate(keys):  # step line: each cap holds until the next period starts
    x = ym(k) - 1 / 24; nx = (ym(keys[i + 1]) - 1 / 24) if i + 1 < len(keys) else 2027.25
    xs += [round(x, 3), round(nx - 0.002, 3)]; ys += [cap[k], cap[k]]
ex, ey = [], []
for k in epg:
    x = ym(k) - 1 / 24; ex += [round(x, 3), round(x + 0.248, 3)]; ey += [epg[k], epg[k]]
pk = max(cap.items(), key=lambda kv: kv[1]); lo = min(cap.items(), key=lambda kv: kv[1])
facts["D14"] = dict(peak=pk, low=lo, rise=cap["2027-01"] - cap["2026-10"], pct=round((cap["2027-01"] / cap["2026-10"] - 1) * 100),
                    peak_x_low=round(pk[1] / lo[1], 1), epg_saving=pk[1] - 2500)
x0, x1, spy, lead = 2019.0, 2027.25, 3.6, 0.5
race = lead + (x1 - x0) * spy
write("D14", "energy_price_cap_since_2019", "Every Energy Price Cap Since 2019 ⚡💷",
      "Every UK Energy Price Cap Since 2019", "Energy Price Cap",
      "Ofgem default tariff cap, typical dual fuel, direct debit (usage definition changed 2020, 2023, 2026).",
      [{"text": "ENERGY PRICE CAP", "color": "white"}, {"text": "£2,166", "color": "yellow", "size": 170}, {"text": "FROM 1 JANUARY", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": x1, "spy": spy, "lead": lead, "tail": 35.0, "ymin": 0, "ymax": 5000,
       "yticks": [0, 1000, 2000, 3000, 4000, 5000], "prefix": "£", "suffix": "", "xstep": 1,
       "series": [{"name": "Price cap", "xs": xs, "ys": ys, "color": RED, "decimals": 0},
                  ],
       "events": [{"x": ym("2020-10"), "y": 1042, "text": "LOWEST: £1,042", "sub": "Oct 2020 to Mar 2021", "dur": 3.0},
                  {"x": ym("2022-10"), "y": 3549, "text": "+£1,578 IN ONE GO", "sub": "October 2022", "dur": 3.0},
                  {"x": ym("2023-01"), "y": 4279, "text": "PEAK: £4,279", "sub": "Households paid £2,500", "dur": 3.5},
                  {"x": ym("2026-07"), "y": 1663, "text": "NEW USAGE BASIS", "sub": "Old basis: £1,862", "dur": 1.2},
                  {"x": ym("2027-01"), "y": 2166, "text": "£2,166 FROM 1 JAN", "sub": "+£443 (+26%)", "dur": 3.0}],
       "after": after_pages(race - lead, [
           P("NEW CAP FROM 1 JANUARY", "£2,166", "UP £443 (+26%)"),
           P("THE PEAK, JAN-MAR 2023", "£4,279", "4.1x THE 2020 LOW"),
           P("BUT HOUSEHOLDS PAID", "£2,500", "THE ENERGY PRICE GUARANTEE"),
           P("JANUARY'S CAP IS THE", "HIGHEST", "SINCE JUNE 2023", sb=100),
           P("THE CAP LIMITS", "UNIT PRICES", "NOT YOUR TOTAL BILL", sb=100),
           P("WHAT'S YOUR", "BILL NOW?", "TELL ME BELOW")], gap=5.2)})

# ---------- D15 GDP & recessions ----------
g = ld("D15_gdp_growth_recessions"); gs = g["series"]["GDP q/q growth % (IHYQ, CVM SA)"]
pts = {k: v for k, v in gs.items() if k >= "1973-Q1"}
negs = sum(1 for v in pts.values() if v < 0)
facts["D15"] = dict(n=len(pts), negs=negs, latest=list(gs.items())[-1], rec=[r for r in g["recessions"] if r["start"] >= "1973"])
x0, x1, spy, lead = 1973.0, yq("2026-Q3") + 0.05, 1.0, 0.5
race = lead + (x1 - x0) * spy
write("D15", "gdp_every_quarter_since_1973", "Every UK Recession in 50 Years, in One Chart 📉",
      "Every UK Recession in 50 Years", "Recession",
      "ONS GDP, quarter-on-quarter growth, CVM, seasonally adjusted (IHYQ), 1973 Q1 to 2026 Q3.",
      [{"text": "UK RECESSION?", "color": "white"}, {"text": "0.0%", "color": "yellow", "size": 170}, {"text": "GROWTH IN OCTOBER", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": round(x1, 3), "spy": spy, "lead": lead, "tail": 13.5, "ymin": -20, "ymax": 20,
       "yticks": [-20, -10, 0, 10, 20], "prefix": "", "suffix": "%", "xstep": 10,
       "series": [{"name": "GDP growth", "xs": [yq(k) for k in pts], "ys": list(pts.values()), "color": BLUE, "decimals": 1, "width": 6}],
       "events": [{"x": yq("1974-Q1"), "y": gs["1974-Q1"], "text": "1974: -2.8%", "sub": "Oil shock recession", "dur": 3.0},
                  {"x": yq("1980-Q1"), "y": gs["1980-Q1"], "text": "1980-81", "sub": "5 quarters of falls", "dur": 3.0},
                  {"x": yq("1990-Q3"), "y": gs["1990-Q3"], "text": "1990-91", "sub": "5 quarters of falls", "dur": 3.0},
                  {"x": yq("2008-Q2"), "y": gs["2008-Q2"], "text": "2008-09 CRASH", "sub": "5 quarters of falls", "dur": 3.0},
                  {"x": yq("2020-Q2"), "y": gs["2020-Q2"], "text": "2020: -19.9%", "sub": "Worst quarter on record", "dur": 3.0},
                  {"x": yq("2023-Q3"), "y": gs["2023-Q3"], "text": "2023", "sub": "Two small falls", "dur": 2.5}],
       "after": after_pages(race - lead, [
           P("RECESSIONS SINCE 1973", "7", "2 OR MORE FALLING QUARTERS"),
           P("LATEST QUARTER", "+0.7%", "JULY-SEPTEMBER 2026"),
           P("BUT IN OCTOBER", "0.0%", "NO GROWTH (ONS, 11 DEC)"),
           P("RECESSION IN 2027?", "YES OR NO?", "TELL ME BELOW")], gap=3.2)})

# D16 saving ratio dropped: failed verification (series page values didn't match ONS bulletins)

# ---------- D17 public debt ----------
pdb = ld("D17_public_debt_since_1993"); ds = pdb["series"]["PSND ex banks % of GDP (HF6X)"]
x0, x1, spy, lead = 1993.0, ym("2026-10") + 0.05, 1.5, 0.5
race = lead + (x1 - x0) * spy
facts["D17"] = dict(first=ds["1993-03"], latest=ds["2026-10"], mult=round(ds["2026-10"] / ds["1993-03"], 1), bn=pdb["series"]["PSND ex banks £bn (HF6W)"]["2026-10"])
write("D17", "public_debt_since_1993", "UK Debt Just Passed £3 Trillion 🇬🇧💷".replace("🇬🇧", "🏛️"),
      "UK Government Debt as a Share of the Economy", "Debt",
      "ONS public sector net debt excl. public sector banks, % of GDP (HF6X); £bn (HF6W).",
      [{"text": "UK NATIONAL DEBT", "color": "white"}, {"text": "95.8%", "color": "yellow", "size": 170}, {"text": "OF GDP", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": round(x1, 3), "spy": spy, "lead": lead, "tail": 14.5, "ymin": 0, "ymax": 120,
       "yticks": [0, 20, 40, 60, 80, 100, 120], "prefix": "", "suffix": "%", "xstep": 5,
       "series": [{"name": "Debt", "xs": [ym(k) for k in ds], "ys": list(ds.values()), "color": RED, "decimals": 1}],
       "events": [{"x": ym("2002-02"), "y": ds["2002-02"], "text": "27.5% IN 2002", "sub": "Low point after 1993", "dur": 3.0},
                  {"x": ym("2009-12"), "y": ds["2009-12"], "text": "2008 CRASH", "sub": "36% to 61% in two years", "dur": 3.5},
                  {"x": ym("2020-09"), "y": ds["2020-09"], "text": "97.8% IN 2020", "sub": "The peak, Covid", "dur": 3.0},
                  {"x": ym("2026-10"), "y": ds["2026-10"], "text": "OVER £3 TRILLION", "sub": "£3,058bn, Oct 2026", "dur": 3.0}],
       "after": after_pages(race - lead, [
           P("NET DEBT, OCT 2026", "£3,058bn", "95.8% OF GDP", sb=100),
           P("IN 1993 IT WAS", "26.7%", "OF GDP: NOW 3.6x"),
           P("SHOULD THE UK", "CUT ITS DEBT?", "TELL ME BELOW")], gap=4.6)})

# ---------- D18 youth unemployment ----------
y = ld("D18_youth_unemployment"); yy = y["series"]["Unemployment rate 16-24 % SA (MGWY)"]; ya = y["series"]["Unemployment rate 16+ % SA (MGSX)"]
x0, x1, spy, lead = 1992.0, ym("2026-09") + 0.05, 1.4, 0.5
race = lead + (x1 - x0) * spy
facts["D18"] = dict(latest=(yy["2026-09"], ya["2026-09"]), peak=max(yy.items(), key=lambda kv: kv[1]), low=min(yy.items(), key=lambda kv: kv[1]),
                    ratio=round(yy["2026-09"] / ya["2026-09"], 1))
write("D18", "youth_unemployment", "1 in 7 Young People in the Jobs Market Are Unemployed 📉",
      "UK Youth Unemployment vs Everyone", "Youth",
      "ONS Labour Force Survey unemployment rate, 16-24 (MGWY) and 16+ (MGSX), SA, 3-month avg.",
      [{"text": "YOUTH UNEMPLOYMENT", "color": "white"}, {"text": "15.1%", "color": "yellow", "size": 170}, {"text": "3.3x THE OVERALL RATE", "color": "grey", "size": 80}],
      {"type": "line_race2", "x0": x0, "x1": round(x1, 3), "spy": spy, "lead": lead, "tail": 16.0, "ymin": 0, "ymax": 30,
       "yticks": [0, 5, 10, 15, 20, 25, 30], "prefix": "", "suffix": "%", "xstep": 5,
       "series": [{"name": "Aged 16-24", "xs": [ym(k) for k in yy], "ys": list(yy.values()), "color": RED, "decimals": 1},
                  {"name": "All ages", "xs": [ym(k) for k in ya], "ys": list(ya.values()), "color": BLUE, "decimals": 1}],
       "events": [{"x": ym("2011-11"), "y": yy["2011-11"], "text": "22.5% IN 2011", "sub": "The peak", "dur": 3.5},
                  {"x": ym("2022-07"), "y": yy["2022-07"], "text": "9.3% IN 2022", "sub": "The lowest", "dur": 3.0},
                  {"x": ym("2026-05"), "y": yy["2026-05"], "text": "16.4% IN 2026", "sub": "Highest since 2014", "dur": 3.0}],
       "after": after_pages(race - lead, [
           P("AGED 16-24", "15.1%", "JULY-SEPTEMBER 2026"),
           P("ALL AGES", "4.6%", "YOUNG PEOPLE: 3.3x"),
           P("SINCE THE 2022 LOW", "+5.8 PTS", "ALL AGES +1.0 PT", sb=100),
           P("HOW LONG DID YOUR", "FIRST JOB", "HUNT TAKE?")], gap=3.8)})

# ---------- D19 pay vs prices ----------
pv = ld("D19_pay_vs_prices"); pay = pv["series"]["AWE total pay growth % (KAC3, 3m avg y/y)"]; cpi = pv["series"]["CPI annual rate % (D7G7)"]
cpi2 = {k: v for k, v in cpi.items() if k >= "2001-03"}
beat = pv["prices_beat_pay_months"]
x0, x1, spy, lead = 2001.0, ym("2026-10") + 0.05, 1.5, 0.5
race = lead + (x1 - x0) * spy
facts["D19"] = dict(beat=len(beat), of=len([k for k in pay if k in cpi]), latest=(pay["2026-09"], cpi["2026-09"], cpi["2026-10"]))
write("D19", "pay_vs_prices", "Is Your Pay Rise Beating Prices? 25 Years of Data 💷",
      "Pay Rises vs Prices Since 2001", "Pay vs Prices",
      "ONS: average weekly earnings growth, total pay, 3-month avg (KAC3) vs CPI annual rate (D7G7).",
      [{"text": "PRICES BEAT PAY", "color": "white"}, {"text": "102", "color": "yellow", "size": 170}, {"text": "MONTHS SINCE 2001", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": round(x1, 3), "spy": spy, "lead": lead, "tail": 25.6, "ymin": -4, "ymax": 14,
       "yticks": [-4, 0, 4, 8, 12], "prefix": "", "suffix": "%", "xstep": 5,
       "series": [{"name": "Pay", "xs": [ym(k) for k in pay], "ys": list(pay.values()), "color": GREEN, "decimals": 1},
                  {"name": "Prices", "xs": [ym(k) for k in cpi2], "ys": list(cpi2.values()), "color": RED, "decimals": 1}],
       "shade": {"above": "Prices", "below": "Pay", "color": [225, 40, 70, 70], "label": "Prices beat pay"},
       "events": [{"x": ym("2009-03"), "y": pay["2009-03"], "text": "PAY -2.9%", "sub": "March 2009", "dur": 3.0},
                  {"x": ym("2013-06"), "y": cpi["2013-06"], "text": "45 MONTHS", "sub": "Prices beat pay, 2010-14", "dur": 3.5},
                  {"x": ym("2021-06"), "y": pay["2021-06"], "text": "PAY +8.9%", "sub": "Covid bounce, 2021", "dur": 3.0},
                  {"x": ym("2022-10"), "y": cpi["2022-10"], "text": "PRICES +11.1%", "sub": "October 2022", "dur": 3.0}],
       "after": after_pages(race - lead, [
           P("PRICES BEAT PAY IN", "102", "OF 307 MONTHS (33%)"),
           P("LONGEST STRETCH", "45 MONTHS", "MAY 2010 TO JAN 2014", sb=100),
           P("SEPTEMBER 2026", "3.6% vs 3.5%", "PAY JUST AHEAD", sb=100),
           P("NEW PAY FIGURES", "OUT TODAY", "15 DECEMBER 2026", sb=100),
           P("DID YOUR PAY", "BEAT 3.6%?", "TELL ME BELOW")], gap=4.6)})

# ---------- D20 food vs all prices ----------
f = ld("D20_food_vs_inflation"); fd = f["series"]["CPI food & non-alcoholic beverages annual rate % (D7G8)"]; al = f["series"]["CPI all items annual rate % (D7G7)"]
x0, x1, spy, lead = 1989.0, ym("2026-10") + 0.05, 1.3, 0.5
race = lead + (x1 - x0) * spy
facts["D20"] = dict(f["facts"])
write("D20", "food_vs_inflation", "Food Prices vs Everything Else Since 1989 🛒",
      "Food Inflation vs All Prices Since 1989", "Food",
      "ONS CPI annual rates: food & non-alcoholic drinks (D7G8) vs all items (D7G7).",
      [{"text": "FOOD INFLATION", "color": "white"}, {"text": "19.1%", "color": "yellow", "size": 170}, {"text": "THE 2023 PEAK", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": round(x1, 3), "spy": spy, "lead": lead, "tail": 14.7, "ymin": -4, "ymax": 24,
       "yticks": [-4, 0, 4, 8, 12, 16, 20, 24], "prefix": "", "suffix": "%", "xstep": 5,
       "series": [{"name": "Food", "xs": [ym(k) for k in fd], "ys": list(fd.values()), "color": GOLD, "decimals": 1},
                  {"name": "All prices", "xs": [ym(k) for k in al], "ys": list(al.values()), "color": BLUE, "decimals": 1}],
       "shade": {"above": "Food", "below": "All prices", "color": [240, 160, 20, 70], "label": "Food rising faster"},
       "events": [{"x": ym("2008-08"), "y": fd["2008-08"], "text": "2008 FOOD SPIKE", "sub": f"Food +{fd['2008-08']}%", "dur": 3.0},
                  {"x": ym("2015-02"), "y": fd["2015-02"], "text": "FOOD GOT CHEAPER", "sub": "-3.3%, Feb 2015", "dur": 3.0},
                  {"x": ym("2023-03"), "y": fd["2023-03"], "text": "19.1% IN 2023", "sub": "Highest on this chart", "dur": 3.0}],
       "after": after_pages(race - lead, [
           P("FOOD INFLATION, OCT 2026", "0.9%", "ALL PRICES 3.6%"),
           P("FOOD PRICES SINCE JAN 2016", "+47%", "ONS FOOD INDEX"),
           P("WHAT'S GONE UP MOST", "IN YOUR", "SHOPPING?")], gap=4.6)})
print(json.dumps(facts, indent=0, default=str))
