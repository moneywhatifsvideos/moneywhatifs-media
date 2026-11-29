"""Builds data specs D08-D13 from the sourced JSON in ~/media/data (no invented points)."""
import json, os
DATA = os.path.expanduser("~/media/data"); OUT = os.path.expanduser("~/media/engine/specs")
ld = lambda f: json.load(open(f"{DATA}/{f}.json"))
def ym(k):  # '2003-06' -> fractional year at mid-month
    y, m = k.split("-")[:2]; return round(int(y) + (int(m) - 0.5) / 12, 3)

def after_pages(race_end, pages, gap=4.6):
    return [{"at": round(race_end + 0.6 + i * gap, 2), "y": 640, "items": p} for i, p in enumerate(pages)]
def P(a, b, c, ca="grey", cb="yellow", cc="white", sa=60, sb=110, sc=70):
    return [{"text": a, "color": ca, "size": sa}, {"text": b, "color": cb, "size": sb}, {"text": c, "color": cc, "size": sc}]

def write(code, name, title, banner, hl, footnote, thumb, scene):
    lead = scene["lead"]; dur = lead + (scene["x1"] - scene["x0"]) * scene["spy"] + scene["tail"]
    d = {"slug": f"TheMoneyWhatIfs_{code}_{name}", "kind": "data", "light": True, "footnote_y": 1640, "title": title,
         "banner": {"text": banner, "highlight": hl}, "footnote": footnote, "thumbnail": {"lines": thumb}, "scenes": [scene]}
    json.dump(d, open(f"{OUT}/{code}_{name}.json", "w"), indent=1, ensure_ascii=False)
    print(code, name, "planned length", round(dur, 1), "footnote chars", len(footnote))

facts = {}
# ---------- D08 energy ----------
e = ld("D08_energy_prices_since_1988"); s = e["series_rebased_jan1988_100"]
ser = []
for nm, colr in (("Gas", [225, 40, 70]), ("Electricity", [240, 160, 20]), ("All prices", [40, 80, 220])):
    src = s["All items" if nm == "All prices" else nm]
    ser.append({"name": nm, "xs": [ym(k) for k in src], "ys": list(src.values()), "color": colr, "decimals": 0})
x0, x1, spy, lead = 1988.0, 2026.84, 1.2, 0.5
race = lead + (x1 - x0) * spy
gas, el, al = s["Gas"], s["Electricity"], s["All items"]
gpk = max(gas.items(), key=lambda kv: kv[1]); epk = max(el.items(), key=lambda kv: kv[1])
facts["D08"] = dict(gas=round(gas["2026-10"] / 100, 2), el=round(el["2026-10"] / 100, 2), all=round(al["2026-10"] / 100, 2), gpk=gpk, epk=epk,
                    gas_jun_oct=round((e["series"]["Gas"]["2026-10"] / e["series"]["Gas"]["2026-06"] - 1) * 100, 1))
write("D08", "energy_prices_since_1988", "Gas Prices Are Up 6.8x Since 1988 🔥💷",
      "How Much Have UK Energy Prices Risen Since 1988?", "Energy Prices",
      "ONS CPI indices: gas D7DU, electricity D7DT, all items D7BT (Jan 1988=100). Cap: Ofgem.",
      [{"text": "UK GAS PRICES", "color": "white"}, {"text": "x6.8", "color": "yellow", "size": 170}, {"text": "SINCE 1988", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": x1, "spy": spy, "lead": lead, "tail": 18.6, "ymin": 0, "ymax": 1000,
       "yticks": [0, 200, 400, 600, 800, 1000], "prefix": "", "suffix": "", "xstep": 5, "series": ser,
       "subtitle": "Price index, January 1988 = 100",
       "events": [{"x": ym(gpk[0]), "y": gpk[1], "text": "GAS PEAK 2023", "sub": f"x{gpk[1]/100:.1f} since 1988", "dur": 3.5},
                  {"x": ym("2026-10"), "y": gas["2026-10"], "text": "RISING AGAIN", "sub": f"Gas +{facts['D08']['gas_jun_oct']}% since June", "dur": 3.0}],
       "after": after_pages(race - lead, [
           P("GAS SINCE 1988", f"x{facts['D08']['gas']:.1f}", "PRICES OVERALL x3.0"),
           P("ELECTRICITY SINCE 1988", f"x{facts['D08']['el']:.1f}", "PEAK x7.3 IN 2023"),
           P("NEW PRICE CAP FROM JAN", "+26%", "£2,166 A YEAR (OFGEM)"),
           P("HOW MUCH IS", "YOUR BILL?", "TELL ME BELOW")])})

# ---------- D09 unemployment ----------
u = ld("D09_unemployment_since_1971"); us = u["series"]["Unemployment rate 16+ SA (%)"]
items = {k: v for k, v in us.items() if k >= "1975-01"}
upk = max(items.items(), key=lambda kv: kv[1]); ulo = min(items.items(), key=lambda kv: kv[1])
x0, x1, spy, lead = 1975.0, ym("2026-08") + 0.05, 1.0, 0.5
race = lead + (x1 - x0) * spy
facts["D09"] = dict(peak=upk, low=ulo, latest=us["2026-08"])
write("D09", "unemployment_since_1975", "UK Unemployment Is 4.6%. Is That High? 📉",
      "UK Unemployment: Is 4.6% High or Low?", "4.6%",
      "ONS Labour Force Survey, unemployment rate 16+, seasonally adjusted (MGSX), 3-month avg.",
      [{"text": "UK UNEMPLOYMENT", "color": "white"}, {"text": "4.6%", "color": "yellow", "size": 170}, {"text": "HIGH OR LOW?", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": round(x1, 3), "spy": spy, "lead": lead, "tail": 11.6, "ymin": 0, "ymax": 14,
       "yticks": [0, 2, 4, 6, 8, 10, 12, 14], "prefix": "", "suffix": "%", "xstep": 10,
       "series": [{"name": "Jobless", "xs": [ym(k) for k in items], "ys": list(items.values()), "color": [225, 40, 70], "decimals": 1}],
       "events": [{"x": ym(upk[0]), "y": upk[1], "text": "11.9% IN 1984", "sub": "The highest on this chart", "dur": 3.5},
                  {"x": ym("1993-01"), "y": us["1993-01"], "text": f"{us['1993-01']}% IN 1993", "sub": "Early-90s recession", "dur": 3.0},
                  {"x": ym("2011-10"), "y": us["2011-10"], "text": f"{us['2011-10']}% IN 2011", "sub": "After the financial crisis", "dur": 3.0},
                  {"x": ym(ulo[0]), "y": ulo[1], "text": "3.6% IN 2022", "sub": "Lowest since the 1970s", "dur": 3.0}],
       "after": after_pages(race - lead, [
           P("UNEMPLOYMENT NOW", "4.6%", "JUL-SEP 2026"),
           P("1984 PEAK", "11.9%", "MORE THAN DOUBLE TODAY")], gap=5.0)})

# ---------- D10 council tax ----------
c = ld("D10_council_tax_since_1993"); ct = c["series"]["Average Band D council tax, England (£)"]
cp = c["series"]["£568 (1993-94) uprated by CPI, April index (£)"]
yx = lambda k: int(k[:4]) + 0.27  # April start of the council tax year
x0, x1, spy, lead = 1993.0, 2026.9, 1.4, 0.5
race = lead + (x1 - x0) * spy
def steps(d):
    xs, ys = [], []
    for k, v in d.items(): xs += [yx(k), yx(k) + 0.999]; ys += [v, v]
    return xs, ys
a_x, a_y = steps(ct); b_x, b_y = steps(cp)
write("D10", "council_tax_since_1993", "Council Tax Has Gone From £568 to £2,392 🏠",
      "Has Council Tax Outrun Inflation Since 1993?", "Council Tax",
      "Avg Band D, England (MHCLG). CPI line: £568 uprated by ONS CPI (D7BT, April).",
      [{"text": "COUNCIL TAX", "color": "white"}, {"text": "£568", "color": "grey", "size": 110}, {"text": "TO £2,392", "color": "yellow", "size": 140}],
      {"type": "line_race2", "x0": x0, "x1": x1, "spy": spy, "lead": lead, "tail": 16.8, "ymin": 0, "ymax": 2500,
       "yticks": [0, 500, 1000, 1500, 2000, 2500], "prefix": "£", "suffix": "", "xstep": 5,
       "series": [{"name": "Council tax", "xs": a_x, "ys": a_y, "color": [225, 40, 70], "decimals": 0},
                  {"name": "With inflation", "xs": b_x, "ys": b_y, "color": [40, 80, 220], "decimals": 0}],
       "shade": {"above": "Council tax", "below": "With inflation", "color": [225, 40, 70], "label": "Above inflation"},
       "events": [{"x": yx("2003-04"), "y": ct["2003-04"], "text": "+12.9% IN 2003", "sub": "Biggest rise: +£126", "dur": 3.5},
                  {"x": yx("2011-12"), "y": ct["2011-12"], "text": "FROZEN", "sub": "No rise in 2011-12", "dur": 3.0},
                  {"x": yx("2023-24"), "y": ct["2023-24"], "text": "OVER £2,000", "sub": "First time, 2023-24", "dur": 3.0}],
       "after": after_pages(race - lead, [
           P("BAND D SINCE 1993-94", "x4.2", "PRICES ONLY x2.2"),
           P("IF IT HAD RISEN WITH CPI", "£1,255", "NOT £2,392"),
           P("2026-27", "+4.9%", "+£111 IN ONE YEAR"),
           P("WHAT DO YOU PAY", "WHERE YOU LIVE?", "COMMENT YOUR AREA")], gap=4.0)})

# ---------- D11 pint ----------
p = ld("D11_price_of_a_pint")["series"]["Draught bitter, per pint (pence) - monthly"]
pts = {k: v for k, v in p.items() if k.endswith("-07")}; pts["2024-12"] = p["2024-12"]; pts["2025-01"] = p["2025-01"]
x0, x1, spy, lead = 1987.0, 2025.1, 1.2, 0.5
race = lead + (x1 - x0) * spy
first = p["1987-02"]
write("D11", "price_of_a_pint", "A Pint Cost 81p in 1987. By 2025? 🍺",
      "How Much Has a Pint Gone Up Since 1987?", "a Pint",
      "ONS avg price, draught bitter per pint (CZMT): Feb 87, July 87-24, Dec 24, Jan 25.",
      [{"text": "A PINT OF BITTER", "color": "white"}, {"text": "81p", "color": "grey", "size": 120}, {"text": "TO £3.80", "color": "yellow", "size": 140}],
      {"type": "line_race2", "x0": x0, "x1": x1, "spy": spy, "lead": lead, "tail": 17.8, "ymin": 0, "ymax": 500,
       "yticks": [0, 100, 200, 300, 400, 500], "prefix": "", "suffix": "p", "xstep": 5,
       "series": [{"name": "Pint", "xs": [ym("1987-02")] + [ym(k) for k in pts], "ys": [first] + list(pts.values()), "color": [240, 160, 20], "decimals": 0}],
       "events": [{"x": ym("1990-07"), "y": p["1990-07"], "text": "£1 A PINT", "sub": "First hit 100p in Dec 1989", "dur": 3.0},
                  {"x": ym("2016-07"), "y": p["2016-07"], "text": "£3 A PINT", "sub": "July 2016", "dur": 3.0},
                  {"x": ym("2024-12"), "y": p["2024-12"], "text": "394p PEAK", "sub": "December 2024", "dur": 3.0}],
       "after": after_pages(race - lead, [
           P("A PINT SINCE 1987", "x4.7", "81p TO 380p"),
           P("THE PEAK", "394p", "DECEMBER 2024"),
           P("LATEST ONS FIGURE", "380p", "JANUARY 2025"),
           P("WHAT DOES A PINT", "COST NEAR YOU?", "COMMENT YOUR AREA")], gap=4.2)})

# ---------- D12 petrol & diesel ----------
f = ld("D12_petrol_diesel_since_2003"); fs = f["series"]
x0, x1, spy, lead = 2003.4, ym("2026-11") + 0.05, 1.5, 0.5
race = lead + (x1 - x0) * spy
write("D12", "petrol_diesel_since_2003", "A Tank of Diesel Cost £42 in 2003. Now? ⛽",
      "What Does a Tank of Fuel Cost Now vs 2003?", "a Tank of Fuel",
      "DESNZ weekly road fuel prices (UK pump average), first week of each month. 55-litre tank.",
      [{"text": "A TANK OF DIESEL", "color": "white"}, {"text": "£42", "color": "grey", "size": 120}, {"text": "TO £108", "color": "yellow", "size": 140}],
      {"type": "line_race2", "x0": x0, "x1": round(x1, 3), "spy": spy, "lead": lead, "tail": 27.6, "ymin": 60, "ymax": 240,
       "yticks": [60, 90, 120, 150, 180, 210, 240], "prefix": "", "suffix": "p", "xstep": 5,
       "series": [{"name": "Diesel", "xs": [ym(k) for k in fs["ULSD diesel"]], "ys": list(fs["ULSD diesel"].values()), "color": [30, 30, 40], "decimals": 1},
                  {"name": "Petrol", "xs": [ym(k) for k in fs["ULSP petrol"]], "ys": list(fs["ULSP petrol"].values()), "color": [40, 160, 80], "decimals": 1}],
       "events": [{"x": ym("2008-07"), "y": fs["ULSD diesel"]["2008-07"], "text": "2008 SPIKE", "sub": "Oil price shock", "dur": 3.0},
                  {"x": ym("2022-07"), "y": fs["ULSP petrol"]["2022-07"], "text": "PETROL RECORD", "sub": "191.55p, July 2022", "dur": 3.5},
                  {"x": ym("2026-10"), "y": fs["ULSD diesel"]["2026-10"], "text": "DIESEL RECORD", "sub": "Weekly record 200.04p, 12 Oct", "dur": 3.5}],
       "after": after_pages(race - lead, [
           P("55 LITRES OF DIESEL", "£108.22", "W/C 16 NOV 2026 (WAS £42.22)", sc=56),
           P("55 LITRES OF PETROL", "£91.89", "W/C 16 NOV 2026 (WAS £41.02)", sc=56),
           P("DIESEL RECORD", "200.04p", "WEEK OF 12 OCT 2026"),
           P("PETROL SINCE 2003", "x2.2", "DIESEL x2.6"),
           P("WHAT DO YOU PAY", "TO FILL UP?", "TELL ME BELOW")], gap=5.0)})

# ---------- D13 Bank Rate ----------
b = ld("D13_bank_rate_since_1975")["series"]["Bank Rate change (%)"]
def dfrac(k):
    import datetime as dt
    y, m, dd = map(int, k.split("-")); d0 = dt.date(y, 1, 1); return round(y + (dt.date(y, m, dd) - d0).days / 365.25, 4)
xs, ys = [], []; prev = None
for k, v in b.items():
    x = dfrac(k)
    if prev is not None: xs.append(round(x - 0.0005, 4)); ys.append(prev)
    xs.append(x); ys.append(v); prev = v
x0, x1, spy, lead = 1975.0, 2026.9, 1.0, 0.5
xs.append(x1); ys.append(prev)
race = lead + (x1 - x0) * spy
write("D13", "bank_rate_since_1975", "Bank Rate Is 4%. Is That Actually High? 🏦",
      "Is a 4% Bank Rate High? 50 Years of UK Interest Rates", "4%",
      "Bank of England, Bank Rate history (every change since Jan 1975).",
      [{"text": "BANK RATE", "color": "white"}, {"text": "4%", "color": "yellow", "size": 170}, {"text": "HIGH OR LOW?", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": x1, "spy": spy, "lead": lead, "tail": 12.0, "ymin": 0, "ymax": 18,
       "yticks": [0, 3, 6, 9, 12, 15, 18], "prefix": "", "suffix": "%", "xstep": 10,
       "series": [{"name": "Bank Rate", "xs": xs, "ys": ys, "color": [40, 80, 220], "decimals": 2}],
       "events": [{"x": dfrac("1979-11-15"), "y": 17.0, "text": "17% IN 1979", "sub": "The highest since 1975", "dur": 3.5},
                  {"x": dfrac("2009-03-05"), "y": 0.5, "text": "0.5% FOR 7 YEARS", "sub": "March 2009 to August 2016", "dur": 3.5},
                  {"x": dfrac("2020-03-19"), "y": 0.1, "text": "0.1% IN 2020", "sub": "The lowest ever", "dur": 3.0},
                  {"x": dfrac("2026-11-05"), "y": 4.0, "text": "UP TO 4%", "sub": "5 November 2026", "dur": 3.0}],
       "after": after_pages(race - lead, [
           P("BANK RATE NOW", "4%", "NEXT DECISION 17 DEC"),
           P("IS 4% HIGH?", "17% IN 1979", "0.1% IN 2020")], gap=5.2)})
print(json.dumps(facts, indent=0, default=str))
