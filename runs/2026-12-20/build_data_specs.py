"""Builds data specs D21-D27 (week of 21-27 Dec 2026) from the sourced JSON in ~/media/data. Only real points; facts computed here."""
import json, os
DATA = os.path.expanduser("~/media/data"); OUT = os.path.expanduser("~/media/engine/specs")
ld = lambda f: json.load(open(f"{DATA}/{f}.json"))
def ym(k):
    y, m = k.split("-")[:2]; return round(int(y) + (int(m) - 0.5) / 12, 3)
def pages(start, ps, gap=4.4):
    return [{"at": round(start + i * gap, 2), "y": 640, "items": p} for i, p in enumerate(ps)]
def P(a, b, c, ca="grey", cb="yellow", cc="white", sa=60, sb=110, sc=70):
    return [{"text": a, "color": ca, "size": sa}, {"text": b, "color": cb, "size": sb}, {"text": c, "color": cc, "size": sc}]
facts = {}
def write(code, name, title, banner, hl, footnote, thumb, scene):
    if scene["type"] == "line_race2":
        race = scene["lead"] + (scene["x1"] - scene["x0"]) * scene["spy"]
    else:
        race = scene["lead"] + (len(scene["years"]) - 1) * scene["spy"]
    dur = race + scene["tail"]
    d = {"slug": f"TheMoneyWhatIfs_{code}_{name}", "kind": "data", "light": True, "footnote_y": 1640, "title": title,
         "banner": {"text": banner, "highlight": hl}, "footnote": footnote, "thumbnail": {"lines": thumb}, "scenes": [scene]}
    json.dump(d, open(f"{OUT}/{code}_{name}.json", "w"), indent=1, ensure_ascii=False)
    print(code, name, "race", round(race, 1), "planned length", round(dur, 1), "footnote chars", len(footnote), "last page", scene["after"][-1]["at"])
RED, BLUE, GOLD, GREEN, DARK, PURPLE, TEAL, GREY, ORANGE, PINK, BROWN = [225, 40, 70], [40, 80, 220], [240, 160, 20], [40, 160, 80], [30, 30, 40], [130, 60, 200], [20, 150, 160], [130, 130, 140], [245, 110, 30], [230, 90, 170], [140, 90, 50]
gbp = lambda v: f"£{v:,.0f}"

# ---------- D21 train fares vs prices (Mon 21 Dec 10:00) ----------
d = ld("D21_train_fares_vs_prices"); rail = d["series"]["RPI rail fares (DOCW, Jan 1987=100)"]; rpi = d["series"]["RPI all items (CHAW, Jan 1987=100)"]
yrs = sorted(rail, key=int)
mr, mp = d["monthly"]["RPI rail fares (DOCW, Jan 1987=100)"], d["monthly"]["RPI all items (CHAW, Jan 1987=100)"]
rx = [int(y) + 0.5 for y in yrs] + [ym("2026-11")]; ry = [rail[y] for y in yrs] + [mr["2026-11"]]; py_ = [rpi[y] for y in yrs] + [mp["2026-11"]]
faster = [y for i, y in enumerate(yrs[1:], 1) if rail[y] / rail[yrs[i - 1]] > rpi[y] / rpi[yrs[i - 1]]]
f = dict(rail_x=round(rail["2025"] / rail["1987"], 2), rpi_x=round(rpi["2025"] / rpi["1987"], 2), faster=len(faster), of=len(yrs) - 1,
         rise91=round((rail["1991"] / rail["1990"] - 1) * 100, 1), rpi91=round((rpi["1991"] / rpi["1990"] - 1) * 100, 1),
         rail09=round((rail["2009"] / rail["2008"] - 1) * 100, 1), rpi09=round((rpi["2009"] / rpi["2008"] - 1) * 100, 1),
         rail22=round((rail["2022"] / rail["2021"] - 1) * 100, 1), rpi22=round((rpi["2022"] / rpi["2021"] - 1) * 100, 1),
         nov_rail=mr["2026-11"], nov_rpi=mp["2026-11"])
f["extra_pct"] = round((rail["2025"] / rail["1987"]) / (rpi["2025"] / rpi["1987"]) * 100 - 100)
facts["D21"] = f
x0, x1, spy, lead = 1987.0, 2027.0, 1.2, 0.5; race = lead + (x1 - x0) * spy
write("D21", "train_fares_vs_prices", "Train Fares vs Prices Since 1987 🚆💷",
      "Train Fares vs Prices Since 1987", "Train Fares",
      "ONS RPI rail fares index (DOCW) and RPI all items (CHAW), Jan 1987 = 100. Annual averages + Nov 2026.",
      [{"text": "TRAIN FARES", "color": "white"}, {"text": f"x{f['rail_x']:.1f}", "color": "yellow", "size": 170}, {"text": "SINCE 1987", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": x1, "spy": spy, "lead": lead, "tail": 15.5, "ymin": 0, "ymax": 600,
       "yticks": [0, 100, 200, 300, 400, 500, 600], "prefix": "£", "suffix": "", "xstep": 5,
       "subtitle": "What £100 in Jan 1987 became",
       "series": [{"name": "Train fares", "xs": rx, "ys": ry, "color": RED, "decimals": 0},
                  {"name": "All prices (RPI)", "xs": rx, "ys": py_, "color": BLUE, "decimals": 0}],
       "shade": {"above": "Train fares", "below": "All prices (RPI)", "color": RED, "label": "FARES AHEAD"},
       "events": [{"x": 1991.5, "y": rail["1991"], "text": f"1991: FARES +{f['rise91']}%", "sub": f"Prices +{f['rpi91']}%", "dur": 3.0},
                  {"x": 2009.5, "y": rail["2009"], "text": f"2009: FARES +{f['rail09']}%", "sub": f"Prices {f['rpi09']}%", "dur": 3.0},
                  {"x": 2022.5, "y": rpi["2022"], "text": f"2022: PRICES +{f['rpi22']}%", "sub": f"Fares +{f['rail22']}%", "dur": 3.0}],
       "after": pages(race + 0.4, [
           P("TRAIN FARES, 1987 TO 2025", f"x{f['rail_x']:.2f}", f"PRICES x{f['rpi_x']:.2f}"),
           P("FARES ROSE FASTER IN", f"{f['faster']} OF {f['of']}", "YEARS"),
           P("£100 OF TRAIN FARES IN JAN 1987", f"£{round(mr['2026-11'])}", f"VS £{round(mp['2026-11'])} IN THE SHOPS (NOV 2026)", sb=120, sc=54),
           P("WHAT'S YOUR", "COMMUTE?", "TELL ME YOUR FARE BELOW")], gap=3.8)})

# ---------- D22 pay by industry (Tue 22 Dec 19:00) ----------
d = ld("D22_pay_by_industry"); s = d["series"]
keep = [("Finance & business services (K5C4)", "Finance & business services", PURPLE), ("Construction (K5CD)", "Construction", ORANGE),
        ("Manufacturing (K5CA)", "Manufacturing", BLUE), ("Whole economy (KAB9)", "GB average", DARK),
        ("Public sector excl. financial services (KAD8)", "Public sector*", GREEN),
        ("Wholesale, retail, hotels & restaurants (K5CG)", "Distribution & hospitality", RED)]
years = list(range(2000, 2026))
items = [{"name": lab, "label": lab, "values": [s[k][str(y)] for y in years], "color": c} for k, lab, c in keep]
fin, ret = s[keep[0][0]], s[keep[5][0]]
f = dict(fin00=fin["2000"], fin25=fin["2025"], fin26=fin["2026-10"], ret00=ret["2000"], ret25=ret["2025"], ret26=ret["2026-10"],
         gap00=fin["2000"] - ret["2000"], gap25=fin["2025"] - ret["2025"], gap26=fin["2026-10"] - ret["2026-10"],
         avg26=s["Whole economy (KAB9)"]["2026-10"], ratio26=round(fin["2026-10"] / ret["2026-10"], 2),
         fin_year26=fin["2026-10"] * 52, ret_year26=ret["2026-10"] * 52)
facts["D22"] = f
spy, lead = 1.5, 0.5; race = lead + (len(years) - 1) * spy
write("D22", "pay_by_industry", "Which Sector Pays the Most in Britain? 💼💷",
      "Which Sector Pays the Most in Britain?", "Pays the Most",
      "ONS AWE total pay, GB, £/wk, SA. *Excl. fin. services. Annual avgs 2000-25; end pages Oct 2026.",
      [{"text": "WHICH SECTOR", "color": "white"}, {"text": "PAYS MOST?", "color": "yellow", "size": 150}, {"text": "2000 TO 2025", "color": "grey", "size": 90}],
      {"type": "bar_race2", "years": years, "items_data": items, "prefix": "£", "suffix": "", "decimals": 0, "spy": spy, "lead": lead, "tail": 25.6,
       "top": 420, "row": 150, "year_y": 1530, "subtitle": "Average weekly pay",
       "after": pages(race + 0.4, [
           P("TOP, OCTOBER 2026", "FINANCE & BUSINESS SERVICES", f"{gbp(f['fin26'])} A WEEK", sb=62),
           P("BOTTOM: DISTRIBUTION,", gbp(f["ret26"]), "HOTELS & RESTAURANTS, A WEEK", sc=56),
           P("THE GAP IN 2000", gbp(f["gap00"]), "A WEEK"),
           P("THE GAP, OCTOBER 2026", gbp(f["gap26"]), f"ABOUT {f['ratio26']:.0f}x THE PAY", cb="red"),
           P("GB AVERAGE, OCT 2026", gbp(f["avg26"]), "A WEEK, BEFORE TAX"),
           P("WHAT DO YOU", "DO FOR WORK?", "AND IS IT ABOVE AVERAGE?")], gap=4.2)})

# ---------- D23 rents vs prices (Wed 23 Dec 16:00) ----------
d = ld("D23_rents_vs_prices"); r = d["series"]["CPI 04.1 Actual rentals for housing index 2015=100 (D7CE)"]; c = d["series"]["CPI all items index 2015=100 (D7BT)"]
yrs = [str(y) for y in range(1988, 2026)]
rb = lambda ser, y: ser[y] / ser["1988"] * 100
xs = [int(y) + 0.5 for y in yrs] + [ym("2026-11")]
ry = [round(rb(r, y), 1) for y in yrs] + [round(r["2026-11"] / r["1988"] * 100, 1)]
cy = [round(rb(c, y), 1) for y in yrs] + [round(c["2026-11"] / c["1988"] * 100, 1)]
faster = [y for i, y in enumerate(yrs[1:], 1) if r[y] / r[yrs[i - 1]] > c[y] / c[yrs[i - 1]]]
f = dict(rent_x=round(r["2025"] / r["1988"], 2), cpi_x=round(c["2025"] / c["1988"], 2), faster=len(faster), of=len(yrs) - 1,
         rent91=round((r["1991"] / r["1990"] - 1) * 100, 1), rent24=round((r["2024"] / r["2023"] - 1) * 100, 1), cpi24=round((c["2024"] / c["2023"] - 1) * 100, 1),
         rent25=round((r["2025"] / r["2024"] - 1) * 100, 1), cpi25=round((c["2025"] / c["2024"] - 1) * 100, 1),
         rent_nov=round((r["2026-11"] / r["2025-11"] - 1) * 100, 1), cpi_nov=round((c["2026-11"] / c["2025-11"] - 1) * 100, 1),
         rent_now=ry[-1], cpi_now=cy[-1], rent25v=ry[-2], cpi25v=cy[-2])
facts["D23"] = f
x0, x1, spy, lead = 1988.0, 2027.0, 1.25, 0.5; race = lead + (x1 - x0) * spy
write("D23", "rents_vs_prices", "Rents vs Everything Else Since 1988 🏠",
      "Rents vs Everything Else Since 1988", "Rents",
      "ONS CPI index: actual rents for housing (D7CE) vs all items (D7BT), rebased 1988 = 100. All tenants.",
      [{"text": "UK RENTS", "color": "white"}, {"text": f"x{f['rent_x']:.1f}", "color": "yellow", "size": 170}, {"text": "1988 TO 2025", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": x1, "spy": spy, "lead": lead, "tail": 14.0, "ymin": 0, "ymax": 450,
       "yticks": [0, 100, 200, 300, 400], "prefix": "£", "suffix": "", "xstep": 5, "subtitle": "What £100 in 1988 became",
       "series": [{"name": "Rents", "xs": xs, "ys": ry, "color": RED, "decimals": 0},
                  {"name": "All prices (CPI)", "xs": xs, "ys": cy, "color": BLUE, "decimals": 0}],
       "shade": {"above": "Rents", "below": "All prices (CPI)", "color": RED, "label": "RENTS AHEAD"},
       "events": [{"x": 1991.5, "y": rb(r, "1991"), "text": f"1991: RENTS +{f['rent91']}%", "sub": "Biggest yearly rise", "dur": 3.0},
                  {"x": 2024.5, "y": rb(r, "2024"), "text": f"2024: RENTS +{f['rent24']}%", "sub": f"Prices +{f['cpi24']}%", "dur": 3.0}],
       "after": pages(race + 0.4, [
           P("RENTS, 1988 TO 2025", f"x{f['rent_x']:.2f}", f"PRICES x{f['cpi_x']:.2f}"),
           P("RENTS ROSE FASTER IN", f"{f['faster']} OF {f['of']}", "YEARS"),
           P("LAST 12 MONTHS", f"+{f['rent_nov']}%", f"PRICES +{f['cpi_nov']}%", cb="red"),
           P("WHAT DO YOU PAY", "IN RENT?", "AND WHERE? COMMENT BELOW")], gap=3.6)})

# ---------- D24 Christmas prices since 1996 (Thu 24 Dec 10:00) ----------
d = ld("D24_christmas_prices_since_1996"); s = d["series"]
keep = [("Sugar, jam, honey, syrups, chocolate & confectionery (01.1.8, D7DC)", "Sweets, choc & sugar", BROWN),
        ("All items (00, D7BT)", "Everything (CPI)", DARK),
        ("Misc. printed matter, stationery & drawing materials (09.5.3/4, D7FM)", "Stationery & cards*", TEAL),
        ("Alcoholic beverages (02.1, D7CA)", "Alcohol", PURPLE),
        ("Games, toys & hobbies (09.3.1, D7FF)", "Toys & games", GREEN),
        ("TVs, audio & video equipment (09.1.1, D7EN)", "TVs & audio", BLUE)]
years = list(range(1996, 2026))
items = [{"name": lab, "label": lab, "values": [round(s[k][str(y)] / s[k]["1996"] * 100, 1) for y in years], "color": col} for k, lab, col in keep]
mult = {lab: s[k]["2025"] / s[k]["1996"] for k, lab, col in keep}
f = {lab: round(m * 100) for lab, m in mult.items()}
tv = s[keep[5][0]]; f["tv08"] = round((tv["2008"] / tv["2007"] - 1) * 100, 1)
ch = s[keep[0][0]]; f["choc23"] = round((ch["2023"] / ch["2022"] - 1) * 100, 1)
facts["D24"] = f
spy, lead = 1.6, 0.5; race = lead + (len(years) - 1) * spy
write("D24", "christmas_prices_since_1996", "Christmas Prices Since 1996: What Got Cheaper? 🎄📺",
      "Christmas Prices Since 1996", "Christmas",
      "ONS CPI indices (quality-adjusted), rebased 1996 = £100. *Stationery & printed matter.",
      [{"text": "CHRISTMAS PRICES", "color": "white"}, {"text": "TVs -88%", "color": "yellow", "size": 150}, {"text": "SWEETS +173%", "color": "red", "size": 90}],
      {"type": "bar_race2", "years": years, "items_data": items, "prefix": "£", "suffix": "", "decimals": 0, "spy": spy, "lead": lead, "tail": 16.7,
       "top": 420, "row": 150, "year_y": 1530, "subtitle": "What £100 of it in 1996 costs",
       "after": pages(race + 0.4, [
           P("£100 OF TVs IN 1996", f"£{f['TVs & audio']}", "IN 2025", cb="green"),
           P("£100 OF TOYS IN 1996", f"£{f['Toys & games']}", "IN 2025", cb="green"),
           P("£100 OF SWEETS & CHOC IN 1996", f"£{f['Sweets, choc & sugar']}", "IN 2025", cb="red"),
           P("WHAT'S THE ONE THING", "YOU'D NEVER", "CUT AT CHRISTMAS?", cb="yellow", sb=100)], gap=3.8)})

# ---------- D25 shopping basket since 1987 (Fri 25 Dec 19:00) ----------
d = ld("D25_shopping_basket_since_1987"); s = d["series"]
B, M, E, S = "White sliced bread, 800g loaf (CZOH)", "Milk, pasteurised, per pint (CZNT)", "Eggs, size 4 (55-60g), per dozen (CZNU)", "Sugar, granulated, per kg (CZNN)"
CIG = "Cigarettes, 20 king size filter (CZMP)"
rpi = ld("D21_train_fares_vs_prices")["series"]["RPI all items (CHAW, Jan 1987=100)"]
def ser(k, name, col): ks = sorted(s[k], key=int); return {"name": name, "xs": [int(y) + 0.5 for y in ks], "ys": [s[k][y] for y in ks], "color": col, "decimals": 0}
f = dict(bread=(s[B]["1987"], s[B]["2024"]), milk=(s[M]["1987"], s[M]["2024"]), eggs=(s[E]["1987"], s[E]["2021"]), sugar=(s[S]["1987"], s[S]["2024"]),
         cig=(s[CIG]["1987"], s[CIG]["2024"]), rpi_x=round(rpi["2024"] / rpi["1987"], 2), rpi_x21=round(rpi["2021"] / rpi["1987"], 2))
f["bread_x"] = round(f["bread"][1] / f["bread"][0], 2); f["milk_x"] = round(f["milk"][1] / f["milk"][0], 2); f["sugar_x"] = round(f["sugar"][1] / f["sugar"][0], 2)
f["eggs_x"] = round(f["eggs"][1] / f["eggs"][0], 2); f["cig_x"] = round(f["cig"][1] / f["cig"][0], 2)
f["bread_if_rpi"] = round(f["bread"][0] * rpi["2024"] / rpi["1987"])
facts["D25"] = f
x0, x1, spy, lead = 1987.0, 2025.0, 1.3, 0.5; race = lead + (x1 - x0) * spy
write("D25", "shopping_basket_since_1987", "What Bread, Milk, Eggs and Sugar Cost Since 1987 🛒",
      "Your Shopping Basket Since 1987", "Shopping Basket",
      "ONS RPI average prices (CZOH, CZNT, CZNU, CZNN, CZMP), pence. End 2024 (eggs 2021).",
      [{"text": "A LOAF IN 1987", "color": "white"}, {"text": f"{f['bread'][0]}p", "color": "yellow", "size": 170}, {"text": "GUESS 2024", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": x1, "spy": spy, "lead": lead, "tail": 13.5, "ymin": 0, "ymax": 300,
       "yticks": [0, 50, 100, 150, 200, 250, 300], "prefix": "", "suffix": "p", "xstep": 5, "subtitle": "Average price in pence",
       "series": [ser(E, "Eggs (dozen)", GOLD), ser(B, "Bread (800g)", BROWN), ser(S, "Sugar (1kg)", BLUE), ser(M, "Milk (pint)", TEAL)],
       "events": [{"x": 2008.5, "y": s[B]["2008"], "text": f"2008: BREAD {s[B]['2008']}p", "sub": f"Up from {s[B]['2007']}p", "dur": 3.0},
                  {"x": 2021.5, "y": s[E]["2021"], "text": "EGGS SERIES ENDS", "sub": f"{s[E]['2021']}p in 2021", "dur": 2.6},
                  {"x": 2023.5, "y": s[S]["2023"], "text": f"2023: SUGAR {s[S]['2023']}p", "sub": f"From {s[S]['2022']}p", "dur": 2.6}],
       "after": pages(race + 0.4, [
           P("A LOAF OF BREAD", f"{f['bread'][0]}p TO {f['bread'][1]}p", f"x{f['bread_x']}", sb=100),
           P("PRICES OVERALL (RPI)", f"x{f['rpi_x']}", f"SO A LOAF 'SHOULD' BE {f['bread_if_rpi']}p"),
           P("20 CIGARETTES", f"£{f['cig'][0] / 100:.2f} TO £{f['cig'][1] / 100:.2f}", f"x{f['cig_x']}", cb="red", sb=100),
           P("WHAT DID A LOAF", "COST WHEN", "YOU WERE A KID?", cb="yellow", sb=100)], gap=3.4)})

# ---------- D26 what got more expensive since 1988 (Sat 26 Dec 16:00) ----------
d = ld("D26_what_got_expensive_since_1988"); s = d["series"]
lab = {"00 All items (D7BT)": ("Everything (CPI)", DARK), "01 Food & non-alcoholic beverages (D7BU)": ("Food", GREEN),
       "02 Alcohol & tobacco (D7BV)": ("Alcohol & tobacco", PURPLE), "03 Clothing & footwear (D7BW)": ("Clothes & shoes", PINK),
       "05 Furniture & household goods (D7BY)": ("Furniture & home", BROWN), "06 Health (D7BZ)": ("Health", TEAL),
       "07 Transport (D7C2)": ("Transport", BLUE), "08 Communication (D7C3)": ("Phones & post", GREY),
       "09 Recreation & culture (D7C4)": ("Recreation & culture", ORANGE), "10 Education (D7C5)": ("Education", RED),
       "11 Restaurants & hotels (D7C6)": ("Eating out & hotels", GOLD)}
years = list(range(1988, 2026))
items = [{"name": l, "label": l, "values": [round(s[k][str(y)] / s[k]["1988"] * 100, 1) for y in years], "color": col} for k, (l, col) in lab.items()]
f = {l: round(s[k]["2025"] / s[k]["1988"] * 100) for k, (l, col) in lab.items()}
ed = s["10 Education (D7C5)"]; f["ed12"], f["ed15"] = ed["2012"], ed["2015"]
facts["D26"] = f
spy, lead = 1.25, 0.5; race = lead + (len(years) - 1) * spy
write("D26", "what_got_expensive_since_1988", "What's Got Most Expensive Since 1988? Guess #1 📈",
      "What's Got Most Expensive Since 1988?", "Most Expensive",
      "ONS CPI divisions (D7BT, D7BU-BW, D7BY-C6), 1988 = £100. Housing & energy not shown.",
      [{"text": "GUESS WHAT ROSE", "color": "white"}, {"text": "x11.7", "color": "yellow", "size": 170}, {"text": "SINCE 1988", "color": "grey", "size": 90}],
      {"type": "bar_race2", "years": years, "items_data": items, "prefix": "£", "suffix": "", "decimals": 0, "spy": spy, "lead": lead, "tail": 16.7,
       "top": 400, "row": 96, "year_y": 1530, "subtitle": "What £100 of it in 1988 costs",
       "after": pages(race + 0.4, [
           P("NUMBER 1: EDUCATION", f"£{f['Education']:,}", "FOR £100 OF 1988 FEES", sb=120),
           P("ONLY ONE GOT CHEAPER", "CLOTHES", f"£100 TO £{f['Clothes & shoes']}", cb="green"),
           P("EVERYTHING (CPI)", f"£{f['Everything (CPI)']}", "FOR £100 IN 1988"),
           P("WHAT'S GONE UP MOST", "FOR YOU?", "TELL ME BELOW")], gap=3.8)})

# ---------- D27 public vs private pay (Sun 27 Dec 10:00) ----------
d = ld("D27_public_vs_private_pay"); pu = d["series"]["Public sector (KAJ5)"]; pr = d["series"]["Private sector (KAJ2)"]
yrs = [str(y) for y in range(2000, 2026)]
xs = [int(y) + 0.5 for y in yrs] + [ym("2026-10")]
gaps = {y: pu[y] - pr[y] for y in yrs}
gmax = max(gaps.items(), key=lambda kv: kv[1]); gmin = min(gaps.items(), key=lambda kv: kv[1])
f = dict(pu00=pu["2000"], pr00=pr["2000"], pu26=pu["2026-10"], pr26=pr["2026-10"], gap00=gaps["2000"], gap26=pu["2026-10"] - pr["2026-10"],
         gmax=gmax, gmin=gmin, pu_x=round(pu["2025"] / pu["2000"], 2), pr_x=round(pr["2025"] / pr["2000"], 2),
         pu_yr=pu["2026-10"] * 52, pr_yr=pr["2026-10"] * 52, pu_xn=round(pu["2026-10"] / pu["2000"], 2), pr_xn=round(pr["2026-10"] / pr["2000"], 2))
facts["D27"] = f
x0, x1, spy, lead = 2000.0, 2027.0, 1.6, 0.5; race = lead + (x1 - x0) * spy
write("D27", "public_vs_private_pay", "Public vs Private Sector Pay Since 2000 💼",
      "Public vs Private Sector Pay", "Public vs Private",
      "ONS weekly regular pay, GB, SA: public (KAJ5, incl. public banks) vs private (KAJ2).",
      [{"text": "PUBLIC vs PRIVATE", "color": "white"}, {"text": f"£{f['gap26']} A WEEK", "color": "yellow", "size": 150}, {"text": "WHO'S PAID MORE?", "color": "grey", "size": 90}],
      {"type": "line_race2", "x0": x0, "x1": x1, "spy": spy, "lead": lead, "tail": 19.6, "ymin": 200, "ymax": 800,
       "yticks": [200, 300, 400, 500, 600, 700, 800], "prefix": "£", "suffix": "", "xstep": 5, "subtitle": "Average weekly pay (regular)",
       "series": [{"name": "Public sector", "xs": xs, "ys": [pu[y] for y in yrs] + [pu["2026-10"]], "color": GREEN, "decimals": 0},
                  {"name": "Private sector", "xs": xs, "ys": [pr[y] for y in yrs] + [pr["2026-10"]], "color": PURPLE, "decimals": 0}],
       "events": sorted([{"x": int(gmax[0]) + 0.5, "y": pu[gmax[0]], "text": f"{gmax[0]}: GAP £{gmax[1]}", "sub": "Widest gap (annual avg)", "dur": 3.0},
                  {"x": int(gmin[0]) + 0.5, "y": pu[gmin[0]], "text": f"{gmin[0]}: GAP £{gmin[1]}", "sub": "Narrowest (annual avg)", "dur": 3.0}], key=lambda e: e["x"]),
       "after": pages(race + 0.4, [
           P("PUBLIC SECTOR, OCT 2026", gbp(f["pu26"]), "A WEEK"),
           P("PRIVATE SECTOR, OCT 2026", gbp(f["pr26"]), "A WEEK", cb="white"),
           P("2000 TO OCT 2026", f"x{f['pu_xn']} vs x{f['pr_xn']}", "PUBLIC vs PRIVATE", sb=100),
           P("AVERAGES HIDE A LOT:", "DIFFERENT JOBS", "NOT LIKE-FOR-LIKE", sb=90),
           P("PUBLIC OR PRIVATE:", "WHICH ARE YOU?", "AND WHICH PAYS BETTER?")], gap=3.8)})

json.dump(facts, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data_facts.json"), "w"), indent=1, default=str)
print(json.dumps(facts, indent=0, default=str)[:3000])
