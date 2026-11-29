"""Builds the glow specs G23-G31 for the week of 30 Nov 2026 (all numbers computed in calc below)."""
import json, os
OUT = os.path.expanduser("~/media/engine/specs")

def T(text, y=400, size=80, c=None, at=0, **kw):
    e = {"k": "text", "text": text, "x": 540, "y": y, "size": size, "at": at}
    if c: e["c"] = c
    e.update(kw); return e
def CAPS(text, y=330, at=0, size=26, **kw):
    e = {"k": "caps", "text": text, "x": 540, "y": y, "at": at, "size": size}; e.update(kw); return e
def CNT(to, frm=0, at=0.3, dur=1.4, prefix="£", suffix="", y=480, size=150, dec=0, c=None, label=None, **kw):
    e = {"k": "counter", "x": 540, "y": y, "size": size, "at": at, "prefix": prefix, "suffix": suffix, "dec": dec,
         "maxw": 900, "from": frm, "to": to, "dur": dur}
    if c: e["c"] = c
    if label: e["label"] = label
    e.update(kw); return e
def PILL(text, y=1000, at=0, inv=False, **kw):
    e = {"k": "pill", "text": text, "x": 540, "y": y, "at": at, "inv": inv, "size": 26}; e.update(kw); return e
def FIG(x=540, y=1200, s=1.0, pose="stand", at=0, **kw):
    e = {"k": "fig", "x": x, "y": y, "s": s, "pose": pose, "at": at}; e.update(kw); return e
def CROWD(n=5, hero=2, y=1180, s=0.7, x0=160, x1=920, at=0, **kw):
    e = {"k": "crowd", "n": n, "x0": x0, "x1": x1, "y": y, "s": s, "hero": hero, "at": at}; e.update(kw); return e
def ICON(kind, x=540, y=850, s=2.4, at=0, c=None, pop=True, **kw):
    e = {"k": "icon", "kind": kind, "x": x, "y": y, "s": s, "pop": pop, "at": at}
    if c: e["c"] = c
    e.update(kw); return e
def BOX(lines, y=520, w=860, h=240, at=0):
    return {"k": "box", "lines": lines, "y": y, "w": w, "h": h, "at": at}
def BARS(items, y=1150, h=560, w=230, gap=120, at=0):
    return {"k": "bars", "items": items, "y": y, "h": h, "w": w, "gap": gap, "at": at}
def BAR(label, value, at=0.3, c=None, prefix="£", suffix="", dec=0, sub=None):
    b = {"label": label, "value": value, "at": at, "dur": 1.4, "prefix": prefix, "suffix": suffix, "dec": dec}
    if c: b["c"] = c
    if sub: b["sub"] = sub
    return b
def CARDS(items, y=680, w=240, gap=30, at=0):
    return {"k": "cards", "y": y, "w": w, "gap": gap, "at": at, "items": items}
def CARD(icon, label, at=0.3, lit=True, mark=None):
    c = {"icon": icon, "label": label, "at": at, "lit": lit}
    if mark: c["mark"] = mark
    return c
def GRID(rows, cols, n, at=0.3, dur=3.0, y=860, cell=90, mark="check", label=None, mc="gold"):
    g = {"k": "grid", "rows": rows, "cols": cols, "fill": [[at, n, dur]], "y": y, "cell": cell, "mark": mark, "at": 0, "solid": False, "mc": mc}
    if label: g["label"] = label
    return g
def CURVE(ys, at=0.3, dur=3.0, box=(130, 560, 950, 1160), xlabels=None, c=None, head=True, fill=True):
    e = {"k": "curve", "ys": ys, "at": at, "dur": dur, "box": list(box), "head": head, "fill": fill}
    if xlabels: e["xlabels"] = xlabels
    if c: e["c"] = c
    return e
def COINS(at=0.6, n=14, dur=2.4, y0=700, y1=1180): return {"k": "coins", "at": at, "n": n, "dur": dur, "y0": y0, "y1": y1}
def LINE(y=1180, at=0): return {"k": "line", "y": y, "at": at}
def STAIRS(n=9, at=0.3, dur=4.5, s=0.6, y0=1290): return {"k": "stairs", "n": n, "x0": 120, "y0": y0, "w": 92, "h": 72, "at": 0, "climb": {"at": at, "dur": dur}, "s": s}
def DIV(): return {"k": "divider", "x": 540, "y0": 420, "y1": 1260, "at": 0}

def S(lines, els, **kw):
    s = {"type": "glow", "lines": lines, "els": els}; s.update(kw); return s
SP = [[540, 80]]
def Q(text, caps_text):  # closing question scene
    return S([text], [ICON("question", y=600, s=2.6, c="gold"), CAPS(caps_text, y=860, at=0.6), FIG(y=1220, pose="shrug", ring=True)],
             spots=SP, footnote=True)

def spec(code, name, title, footnote, thumb, scenes):
    d = {"slug": f"TheMoneyWhatIfs_{code}_{name}", "title": title, "style": "glow", "voice": "af_heart", "speed": 0.92,
         "footnote": footnote, "thumbnail": thumb, "scenes": scenes}
    json.dump(d, open(f"{OUT}/{code}_{name}.json", "w"), indent=1, ensure_ascii=False)
    words = sum(len(" ".join(s["lines"]).split()) for s in scenes)
    kinds = {e["k"] for s in scenes for e in s["els"]}
    print(code, name, "scenes", len(scenes), "words", words, "kinds", len(kinds))

# ---------- G23 mortgage rates hit 7% ----------
spec("G23", "mortgage_rates_7", "What If Mortgage Rates Hit 7%? 🏠📈",
     "Illustration: £200,000 repayment mortgage over 25 years, rate fixed for the whole term. Bank Rate: Bank of England. Avg 2-year fix: Rightmove, Nov 2026. Not financial advice.",
     {"scene": 5, "lines": [{"text": "7% MORTGAGE?", "size": 110}, {"text": "+£358 A MONTH", "c": "gold", "size": 100}]},
     [
      S(["At seven percent, the same mortgage costs three hundred and fifty-eight pounds more a month than at four percent."],
        [T("7% MORTGAGE", y=380, size=90, c="gold"), CNT(358, 358, at=0, dur=0, prefix="+£", suffix="/mo", y=560, size=120, c="white"),
         ICON("house", y=900, s=2.6, c="red"), LINE(1150)], spots=SP),
      S(["In November, the Bank of England raised Bank Rate to four percent. The next decision is on the seventeenth of December."],
        [CAPS("bank of england · 5 nov 2026"), CNT(4.0, 3.75, at=0.4, dur=1.4, prefix="", suffix="%", dec=2, size=170),
         ICON("arrow_up", x=540, y=830, s=2.0, at=1.0, c="red"), PILL("next decision: 17 dec", y=1060, at=[1, 0.3], inv=True)]),
      S(["Take a two hundred thousand pound repayment mortgage, paid back over twenty-five years."],
        [BOX([{"text": "£200,000 MORTGAGE", "size": 62, "c": "gold"}, {"text": "25 YEARS · REPAYMENT", "size": 52}], y=480),
         CROWD(3, 1, x0=340, x1=740, s=0.75), LINE(1200)]),
      S(["At four percent, you'd pay one thousand and fifty-six pounds a month."],
        [CAPS("monthly payment at 4%"), CNT(1056, size=170), ICON("card", y=820, s=1.8, at=1.2), FIG(y=1150, c="mid")]),
      S(["The average two-year fix is already about five and a half percent. That's one thousand two hundred and twenty-eight pounds."],
        [CAPS("avg 2-year fix · rightmove, nov 2026"), CNT(5.5, 4.0, at=0.3, dur=1.2, prefix="", suffix="%", dec=1, y=470, size=140, c="white"),
         CNT(1228, 1056, at=[1, 0.2], dur=1.4, y=720, size=130), ICON("arrow_up", x=860, y=720, s=1.2, at=[1, 0.4], c="red"), FIG(y=1200, s=0.9, pose="shrug")]),
      S(["Now push it to seven percent. One thousand four hundred and fourteen pounds a month."],
        [BARS([BAR("at 4%", 1056, c="white"), BAR("at 5.5%", 1228, at=0.8), BAR("at 7%", 1414, at=[1, 0.2], c="red")], w=200, gap=80),
         CAPS("monthly payment", y=330)], spots=[[330, 50], [750, 50]]),
      S(["Over twenty-five years, that's about two hundred and twenty-four thousand pounds of interest. More than you borrowed."],
        [CAPS("interest at 7% · 25 years"), CNT(224000, at=0.3, dur=1.6, size=160, c="red"), PILL("more than the £200,000 loan", y=660, at=[0, 3.5]),
         COINS(at=0.8, y0=760, y1=1180)], twist=True, spots=SP, dings=[[0, 0.2]]),
      S(["The twist? Most people don't feel a rate rise straight away. They feel it when their fix ends, all at once.", "Your monthly payment can jump by hundreds of pounds overnight."],
        [CARDS([CARD("clock", "fix ends"), CARD("chart", "new rate", at=[0, 2.5]), CARD("card", "bigger bill", at=[1, 0.5], mark={"kind": "cross", "at": [1, 1.5]})]),
         FIG(y=1230, s=0.95, pose="shrug", at=1, ring=True)]),
      S(["So check when your deal ends. Many lenders let you lock in a new deal months before the old one runs out.", "Shop around early, and compare the fees too."],
        [T("CHECK YOUR END DATE", y=380, size=76, c="gold"), STAIRS(n=8, at=0.4, dur=4.0), ICON("check", x=860, y=560, s=1.4, at=1, c="green")]),
      Q("When does your fix end, and what rate are you on now?", "when does your fix end?"),
     ])

# ---------- G24 40-year mortgage ----------
spec("G24", "forty_year_mortgage", "What If You Took a 40-Year Mortgage? 🏠⏳",
     "Illustration: £200,000 repayment mortgage at 5.5% for the whole term, 25 vs 40 years. Interest rounded. Not financial advice.",
     {"scene": 6, "lines": [{"text": "40-YEAR MORTGAGE", "size": 96}, {"text": "+£127,000 INTEREST", "c": "gold", "size": 92}]},
     [
      S(["A forty-year mortgage cuts your payment by a hundred and ninety-six pounds a month. Here's the catch."],
        [T("40-YEAR MORTGAGE", y=380, size=86), CNT(196, 196, at=0, dur=0, prefix="-£", suffix="/mo", y=560, size=130, c="gold"),
         ICON("house", y=900, s=2.6), PILL("the catch?", y=1180, at=[0, 3.5], inv=True)], spots=SP),
      S(["Same house. Same two hundred thousand pound loan. Same rate, five and a half percent. Only the length changes."],
        [CARDS([CARD("house", "same house"), CARD("pound", "£200,000", at=[0, 1.6]), CARD("chart", "5.5%", at=[0, 3.2])], y=640),
         CROWD(3, 1, x0=340, x1=740, s=0.75, y=1200)]),
      S(["Over twenty-five years, you pay one thousand two hundred and twenty-eight pounds a month."],
        [CAPS("25-year term"), CNT(1228, size=170), FIG(y=1150, c="white"), LINE(1170)]),
      S(["Stretch it to forty years, and it drops to one thousand and thirty-two. On paper, it looks like a great deal."],
        [CAPS("40-year term"), CNT(1032, 1228, at=0.4, dur=1.6, size=170, c="green"), ICON("clock", y=850, s=2.2, at=0.8), FIG(x=820, y=1200, s=0.8, pose="point")]),
      S(["That feels like a pay rise. A hundred and ninety-six pounds back, every single month."],
        [T("+£196 A MONTH", y=400, size=100, c="gold"), COINS(at=0.4, y0=560, y1=1150), FIG(y=1220, pose="up", ring=True)], spots=SP),
      S(["But look at the total interest. Twenty-five years, a hundred and sixty-eight thousand. Forty years, two hundred and ninety-five thousand."],
        [BARS([BAR("25 years", 168000, c="white", sub="approx"), BAR("40 years", 295000, at=[1, 0.3], c="red", sub="approx")]),
         CAPS("total interest paid", y=330)], spots=[[330, 50], [750, 50]]),
      S(["That's a hundred and twenty-seven thousand pounds more, for exactly the same house."],
        [CAPS("extra interest"), CNT(127000, size=170, c="red"), ICON("house", y=860, s=2.0, at=1.2, c="mid"), LINE(1100)],
        twist=True, spots=SP, dings=[[0, 0.2]]),
      S(["And after twenty-five years on the long deal, you'd still owe a hundred and twenty-six thousand pounds. That's more than half the loan."],
        [GRID(4, 10, 25, at=0.2, dur=2.5, y=640, cell=70, label="years paid"), CNT(126000, at=[0, 2.6], y=1040, size=120, c="red", label="still owed")]),
      S(["A longer term can help you get on the ladder. Just plan to overpay, or shorten it, when you can.", "Even five years shorter saves about forty-four thousand pounds of interest."],
        [T("SHORTEN IT LATER", y=380, size=80, c="gold"), STAIRS(n=8, at=0.3, dur=4.2)]),
      Q("Would you take a forty-year mortgage to get the home you want? And why?", "25 or 40 years?"),
     ])

# ---------- G25 house prices fall 10% ----------
spec("G25", "house_prices_fall_10", "What If UK House Prices Fell 10%? 🏠📉",
     "Avg price: HM Land Registry UK HPI, Sep 2026. Illustration: 10% deposit, 25-year repayment mortgage at 5.5%. Not financial advice.",
     {"scene": 5, "lines": [{"text": "PRICES FALL 10%", "size": 100}, {"text": "DEPOSIT GONE", "c": "red", "size": 110}]},
     [
      S(["If house prices fell ten percent, a buyer with a ten percent deposit would own nothing."],
        [T("HOUSE PRICES -10%", y=340, size=86), CNT(0, 0, at=0, dur=0, y=620, size=150, c="red", label="your share of the home"),
         ICON("house", y=900, s=2.6, c="red"), LINE(1150)], spots=SP),
      S(["The official house price index already fell half a percent in September. Small, but the direction matters."],
        [CAPS("hm land registry · uk hpi"), CNT(-0.5, 0, at=0.4, dur=1.2, prefix="", suffix="%", dec=1, size=170, c="red"),
         PILL("september 2026 · on the month", y=700, at=1.0), FIG(y=1200, c="mid", pose="shrug")]),
      S(["The average UK home now costs two hundred and seventy-two thousand, six hundred and forty-two pounds."],
        [CAPS("average uk house price"), CNT(272642, size=140), ICON("house", y=820, s=2.4, at=0.6), LINE(1100)]),
      S(["Put down ten percent, that's twenty-seven thousand two hundred and sixty-four pounds, and borrow the rest."],
        [BOX([{"text": "£27,264 DEPOSIT", "size": 62, "c": "gold"}, {"text": "£245,378 MORTGAGE", "size": 58}], y=500),
         CROWD(3, 1, x0=340, x1=740, s=0.75, y=1200)]),
      S(["Now prices drop ten percent. Your home is worth two hundred and forty-five thousand, three hundred and seventy-eight.", "That's a fall of twenty-seven thousand two hundred and sixty-four pounds."],
        [BARS([BAR("bought for", 272642, c="white"), BAR("worth now", 245378, at=[0, 2.5], c="red")]), CAPS("your home", y=330)],
        spots=[[330, 50], [750, 50]]),
      S(["That's exactly what you owe. Your whole deposit, gone.", "Your home is worth what you owe, and not a penny more."],
        [T("DEPOSIT", y=420, size=90), CNT(0, 27264, at=0.3, dur=1.6, y=600, size=150, c="red"),
         CARDS([CARD("coin", "£27,264", mark={"kind": "cross", "at": 1.6})], y=930, w=260)], twist=True, spots=SP, dings=[[0, 0.2]]),
      S(["Even after a year of payments, you'd still owe ninety-eight percent of what it's worth. Lenders call that loan to value."],
        [CAPS("loan to value after 1 year"), CNT(98, 90, at=0.4, dur=1.6, prefix="", suffix="%", size=170, c="red"),
         GRID(2, 5, 10, at=0.6, dur=2.0, y=900, cell=100, mark="cross", mc="red")]),
      S(["It's only a paper loss unless you sell. But when your fix ends, a loan that big means fewer deals and higher rates."],
        [CARDS([CARD("clock", "fix ends"), CARD("cross", "fewer deals", at=[1, 0.3]), CARD("arrow_up", "higher rates", at=[1, 1.4])]),
         FIG(y=1230, s=0.95, pose="shrug", at=0, ring=True)]),
      S(["But for a first-time buyer, the same fall cuts the deposit you need by two thousand seven hundred and twenty-six pounds."],
        [CAPS("first-time buyer · 10% deposit"), CNT(2726, at=0.6, prefix="-£", size=150, c="green"), STAIRS(n=7, at=0.5, dur=3.8)]),
      Q("Would falling house prices be good news or bad news for you?", "good news or bad?"),
     ])

# ---------- G26 energy cap +£443 ----------
spec("G26", "energy_cap_443", "Your Energy Bill Is Going Up £443 a Year ⚡🔥",
     "Source: Ofgem price cap, Jan–Mar 2027 (typical dual fuel, direct debit, GB). £100 payment: Budget 2026, council tax bands A–D.",
     {"scene": 0, "lines": [{"text": "ENERGY BILLS", "size": 100}, {"text": "+£443 A YEAR", "c": "gold", "size": 120}]},
     [
      S(["From January, the typical energy bill goes up by four hundred and forty-three pounds a year, for a home paying by direct debit."],
        [T("ENERGY BILLS", y=380, size=90), CNT(443, 443, at=0, dur=0, prefix="+£", suffix="/yr", y=560, size=140, c="gold"),
         ICON("house", y=900, s=2.6, c="red"), PILL("from 1 january", y=1180, at=[0, 2.5], inv=True)], spots=SP),
      S(["Ofgem's new price cap is two thousand one hundred and sixty-six pounds, up from one thousand seven hundred and twenty-three."],
        [BARS([BAR("oct-dec", 1723, c="white"), BAR("jan-mar", 2166, at=[0, 3.0], c="red")]), CAPS("typical yearly bill", y=330)],
        spots=[[330, 50], [750, 50]]),
      S(["That's a rise of twenty-six percent. About thirty-seven pounds a month, or one pound twenty-one a day."],
        [CNT(26, at=0.2, dur=1.0, prefix="+", suffix="%", y=420, size=150, c="red"), CNT(37, at=[0, 2.4], dur=1.0, suffix="/month", y=660, size=100, c="white"),
         CNT(1.21, at=[0, 4.0], dur=1.0, suffix="/day", dec=2, y=820, size=100), FIG(y=1220, s=0.9, c="mid")]),
      S(["Gas is hit hardest. The unit price jumps from seven point nine seven pence to ten point nine six."],
        [CAPS("gas · per kwh"), CNT(10.96, 7.97, at=[0, 2.6], dur=1.6, prefix="", suffix="p", dec=2, size=170, c="red"),
         ICON("arrow_up", y=850, s=2.0, at=[0, 2.6], c="red"), LINE(1100)]),
      S(["Electricity goes from twenty-six point three two pence to thirty-two point six nine."],
        [CAPS("electricity · per kwh"), CNT(32.69, 26.32, at=[0, 2.0], dur=1.6, prefix="", suffix="p", dec=2, size=170, c="gold"),
         CROWD(5, 2, y=1150)]),
      S(["Here's what most people get wrong. The cap limits the price of each unit, not your bill. Use more, and you pay more."],
        [BOX([{"text": "CAP = PRICE PER UNIT", "size": 60, "c": "gold"}, {"text": "NOT YOUR TOTAL BILL", "size": 56}], y=500),
         ICON("cross", y=840, s=1.8, at=[1, 0.3], c="red"), FIG(y=1230, pose="point", ring=True)], twist=True, spots=SP, dings=[[1, 0.2]]),
      S(["And the new one hundred pound payment for council tax bands A to D? It covers about twenty-three percent of the rise.", "It's paid by your council, not your energy supplier."],
        [CAPS("£100 payment · bands a-d"), CNT(23, at=[1, 0.3], prefix="", suffix="%", size=170, c="white"),
         GRID(2, 5, 2, at=[1, 0.5], dur=1.2, y=860, cell=100), PILL("of the £443 rise", y=1130, at=[1, 1.5])]),
      S(["One easy check: suppliers often charge less if you pay by direct debit, rather than when the bill arrives. It's worth checking how you pay."],
        [CARDS([CARD("card", "direct debit", mark={"kind": "check", "at": [0, 3.0]}), CARD("phone", "pay on bill", at=[0, 3.8], lit=False)]),
         FIG(y=1230, s=0.95, pose="point", ring=True), LINE(1260)]),
      Q("What's one thing you'll cut back on this winter to cover it?", "what will you cut?"),
     ])

# ---------- G27 inflation: fuel vs food ----------
spec("G27", "inflation_fuel_not_food", "Inflation Is 3.6%. Food Isn't the Reason ⛽",
     "Sources: ONS CPI, Oct 2026; DESNZ weekly road fuel prices; Bank of England MPR, Nov 2026; ONS labour market, Nov 2026.",
     {"scene": 3, "lines": [{"text": "INFLATION 3.6%", "size": 100}, {"text": "FUEL +33%", "c": "red", "size": 120}]},
     [
      S(["Inflation is three point six percent. But food prices rose less than one percent."],
        [T("INFLATION 3.6%", y=340, size=90), CNT(0.9, 0.9, at=0, dur=0, prefix="", suffix="%", dec=1, y=620, size=150, c="green", label="food prices"),
         ICON("bag", y=900, s=2.4), LINE(1150)], spots=SP),
      S(["That's the official figure for October, up from three point five percent.", "So prices overall are rising four times faster than food."],
        [CAPS("ons cpi · october 2026"), CNT(3.6, 3.5, at=0.4, dur=1.4, prefix="", suffix="%", dec=1, size=180, c="gold"), FIG(y=1200, c="mid")]),
      S(["So who gets the blame? Usually the supermarket. But food and soft drinks rose just zero point nine percent."],
        [CARDS([CARD("bag", "food 0.9%", at=[1, 0.5]), CARD("cup", "drinks", at=[1, 1.5])], y=640, w=260),
         CROWD(5, 2, y=1180, pose="shrug")]),
      S(["The real culprit is at the pump. Motor fuel is up thirty-three point two percent in a year."],
        [CAPS("motor fuel · year to october"), CNT(33.2, at=[0, 1.6], dur=1.4, prefix="+", suffix="%", dec=1, size=170, c="red"),
         ICON("car", y=860, s=2.4, at=0.4), LINE(1080)], spots=SP),
      S(["Diesel hit a record two hundred point zero four pence a litre in October. The highest weekly average since the records began in two thousand and three."],
        [CAPS("diesel · week of 12 oct 2026"), CNT(200.04, 150, at=0.4, dur=1.6, prefix="", suffix="p", dec=2, size=160, c="red"),
         CURVE([142.15, 186.75, 200.04], at=0.6, dur=2.4, box=(200, 700, 880, 1150), head=False, c="red",
               xlabels=[[0, "mar"], [0.5, "apr"], [1, "oct"]])]),
      S(["At the mid-November price of one hundred and ninety-six point seven seven pence, a fifty-five litre tank of diesel costs one hundred and eight pounds twenty-two."],
        [CAPS("55 litres at 196.77p · w/c 16 nov"), CNT(108.22, at=0.4, dur=1.6, dec=2, size=160), ICON("car", x=380, y=860, s=1.8, at=0.6),
         ICON("pound", x=700, y=860, s=1.8, at=1.2, c="gold"), FIG(y=1230, s=0.9, pose="shrug")]),
      S(["And fuel doesn't stay at the pump. It moves lorries and deliveries, and ends up in prices everywhere.", "That's why it matters, even if you don't drive."],
        [ICON("car", x=260, y=640, s=1.6, at=0.3), ICON("bag", x=540, y=640, s=1.6, at=[0, 2.0]), ICON("house", x=820, y=640, s=1.6, at=[0, 3.0]),
         LINE(820), T("KNOCK-ON PRICES", y=1000, size=80, c="gold", at=[0, 3.5])], twist=True, spots=SP),
      S(["The Bank of England expects inflation to reach around five percent by the middle of next year."],
        [CAPS("bank of england forecast · q2 2027"), CNT(5, 3.6, at=0.6, dur=1.6, prefix="~", suffix="%", size=170, c="red"),
         STAIRS(n=6, at=0.5, dur=3.0)]),
      S(["Meanwhile, regular pay is growing three point five percent. Already a step behind prices."],
        [BARS([BAR("pay", 3.5, c="white", prefix="", suffix="%", dec=1), BAR("prices", 3.6, at=[0, 2.0], c="red", prefix="", suffix="%", dec=1)]),
         CAPS("pay vs prices", y=330)], spots=[[330, 50], [750, 50]]),
      Q("What's gone up the most for you this year: fuel, food, or something else?", "fuel, food or other?"),
     ])

# ---------- G28 £10 Christmas bonus ----------
spec("G28", "christmas_bonus_10", "The £10 Christmas Bonus Hasn't Changed Since 1972 🎄",
     "Christmas Bonus: gov.uk; House of Commons Library SN/SP/632. Prices: ONS long-run RPI (CDKO), Dec 1972 to Oct 2026.",
     {"scene": 4, "lines": [{"text": "£10 SINCE 1972", "size": 100}, {"text": "SHOULD BE £189", "c": "gold", "size": 110}]},
     [
      S(["Pensioners get a ten pound Christmas bonus. It's been ten pounds since nineteen seventy-two."],
        [CAPS("christmas bonus"), CNT(10, 10, at=0, dur=0, y=470, size=170, c="gold"), T("SINCE 1972", y=640, size=90),
         ICON("coin", y=920, s=2.4, c="gold"), LINE(1150)], spots=SP),
      S(["It's paid automatically each December, to people on the state pension and some other benefits. You don't need to claim it."],
        [CARDS([CARD("check", "automatic"), CARD("bank", "state pension", at=[0, 2.8]), CARD("pound", "tax-free", at=[0, 4.2])]),
         CROWD(5, 2, y=1180, s=0.65)]),
      S(["Back in nineteen seventy-two, ten pounds was real money. A proper Christmas treat."],
        [T("1972", y=420, size=140, c="gold"), FIG(y=1150, s=1.1, pose="up", ring=True), PILL("£10", y=650, at=1.0)]),
      S(["Since then, prices have risen almost nineteen times, on the long-run retail price index.", "That's the Office for National Statistics' long-run measure of prices."],
        [CAPS("prices · dec 1972 to oct 2026"), CNT(18.9, 1, at=0.4, dur=2.0, prefix="×", dec=1, size=170, c="red"),
         CURVE([88.7, 1674.7], at=0.5, dur=2.4, box=(200, 720, 880, 1160), head=False, c="red", xlabels=[[0, "1972"], [1, "2026"]])]),
      S(["To keep up, the bonus would need to be about one hundred and eighty-nine pounds today."],
        [CAPS("£10 in today's money"), CNT(189, 10, at=0.4, dur=1.8, size=180), COINS(at=0.6, y0=700, y1=1180)], spots=SP),
      S(["Instead, it's still ten pounds. In nineteen seventy-two money, that's worth about fifty-three pence.", "Same note. A fraction of the Christmas."],
        [T("STILL £10", y=400, size=100), CNT(53, 1000, at=[1, 0.2], dur=1.8, prefix="", suffix="p", y=620, size=160, c="red", label="in 1972 money"),
         ICON("coin", y=930, s=1.4, at=[1, 1.0], c="mid")], twist=True, dings=[[1, 0.2]]),
      S(["So the real value of the bonus has fallen by about ninety-five percent."],
        [BARS([BAR("worth today", 189, c="gold"), BAR("paid", 10, at=[0, 1.6], c="red")]), CAPS("-95% in real terms", y=330)],
        spots=[[330, 50], [750, 50]]),
      S(["That's what inflation does to any number nobody updates. Nobody cut it. It just never went up.", "Even three percent inflation a year halves a fixed amount in about twenty-three years."],
        [BOX([{"text": "NOT UPDATED", "size": 64, "c": "gold"}, {"text": "= QUIETLY SHRINKING", "size": 56}], y=520),
         GRID(2, 5, 9, at=0.4, dur=2.4, y=900, cell=90, mark="cross", mc="red")]),
      S(["Your savings rate, your pay, your pension. If it doesn't rise every year, it's shrinking."],
        [CARDS([CARD("bank", "savings", mark={"kind": "cross", "at": [0, 3.0]}), CARD("card", "pay", at=[0, 1.2]), CARD("clock", "pension", at=[0, 2.2])]),
         FIG(y=1230, s=0.95, pose="point", ring=True)]),
      Q("What's something that cost ten pounds when you were young? Tell me below.", "what did £10 buy you?"),
     ])

# ---------- G29 Christmas at every salary (mindset) ----------
spec("G29", "christmas_every_salary", "Your £647 Christmas at Every Salary 🎄💷",
     "£647: IPA Christmas Consumer 2026. Take-home after 2026/27 income tax and employee NI (England), 260 working days a year.",
     {"scene": 2, "lines": [{"text": "£647 CHRISTMAS", "size": 100}, {"text": "11.7 DAYS OF WORK?", "c": "gold", "size": 96}]},
     [
      S(["The average Brit plans to spend six hundred and forty-seven pounds on Christmas. But it's not the same Christmas for everyone."],
        [CNT(647, 647, at=0, dur=0, y=430, size=170, c="gold", label="average christmas plan"), T("AT EVERY SALARY", y=620, size=80),
         CROWD(5, 2, y=1150)], spots=SP),
      S(["Let's turn it into days of work, after income tax and National Insurance. Because your time is what you really pay with."],
        [CARDS([CARD("clock", "days of work"), CARD("pound", "after tax", at=[0, 2.6]), CARD("card", "after ni", at=[0, 3.6])]),
         LINE(1000), FIG(y=1230, s=0.9, pose="point")]),
      S(["On fifteen thousand pounds a year, Christmas costs eleven point seven days of work. More than two working weeks."],
        [CAPS("salary £15,000"), CNT(11.7, at=0.6, dur=1.6, prefix="", suffix=" days", dec=1, size=150, c="red"),
         GRID(3, 5, 12, at=0.8, dur=2.4, y=880, cell=90, mark="cross", mc="red")], spots=SP),
      S(["On twenty-five thousand, it's seven point eight days. Still more than a week and a half."],
        [CAPS("salary £25,000"), CNT(7.8, 11.7, at=0.4, dur=1.4, prefix="", suffix=" days", dec=1, size=150), FIG(y=1150, c="mid"), LINE(1170)]),
      S(["On forty thousand, five point two days. A full working week."],
        [CAPS("salary £40,000"), CNT(5.2, 7.8, at=0.4, dur=1.4, prefix="", suffix=" days", dec=1, size=150, c="white"),
         ICON("clock", y=820, s=2.0, at=1.0), PILL("a full working week", y=1040, at=[0, 2.4])]),
      S(["On sixty thousand, three point seven days. On a hundred thousand, two and a half. The gap opens up fast."],
        [BARS([BAR("£60k", 3.7, c="white", prefix="", suffix=" days", dec=1), BAR("£100k", 2.5, at=[1, 0.2], c="gold", prefix="", suffix=" days", dec=1)]),
         CAPS("days of work for £647", y=330)], spots=[[330, 50], [750, 50]]),
      S(["And on a hundred and fifty thousand? One point eight days. Not even two."],
        [CAPS("salary £150,000"), CNT(1.8, at=[0, 2.4], dur=1.2, prefix="", suffix=" days", dec=1, size=160, c="gold"),
         FIG(y=1180, s=1.1, hat="crown", ring=True)], twist=True, spots=SP, dings=[[0, 2.4]]),
      S(["Same presents. Same turkey. But on the lowest salary, you work six times as long for it.", "It's not that one family is better with money. The price just lands differently."],
        [T("SAME CHRISTMAS", y=380, size=80), FIG(x=300, y=1150, s=0.9, c="dim"), FIG(x=780, y=1150, s=0.9, hat="crown"),
         DIV(), T("6× THE WORK", y=560, size=90, c="red", at=[0, 3.0])]),
      S(["Christmas isn't cheap or expensive. It's priced in your hours.", "So before you spend, ask how many days it's worth to you."],
        [T("PRICED IN", y=400, size=96), T("YOUR HOURS", y=520, size=110, c="gold"), STAIRS(n=6, at=0.5, dur=3.0)]),
      Q("How many days of work is your Christmas?", "how many days is yours?"),
     ])

# ---------- G30 LISA penalty ----------
spec("G30", "lisa_penalty_20", "The Lifetime ISA Penalty Was Cut. Probably Not for You 🏠",
     "Source: HMRC, Lifetime ISA withdrawal charge (from 29 Oct 2026); MoneySavingExpert, Budget 2026. Not financial advice.",
     {"scene": 5, "lines": [{"text": "LISA PENALTY CUT?", "size": 96}, {"text": "NOT FOR YOU", "c": "red", "size": 120}]},
     [
      S(["The Budget cut the Lifetime ISA penalty to twenty percent. But probably not for you."],
        [T("LIFETIME ISA PENALTY", y=380, size=80), CNT(20, 20, at=0, dur=0, prefix="", suffix="%", y=580, size=170, c="gold"),
         ICON("cross", y=900, s=2.2, c="red", at=[0, 3.0]), LINE(1150)], spots=SP),
      S(["A Lifetime ISA adds a twenty-five percent bonus. Save four thousand pounds a year, and you get one thousand on top."],
        [CAPS("lifetime isa · 25% bonus"), CNT(4000, at=0.3, dur=1.4, y=470, size=140, c="white"), CNT(1000, at=[1, 1.2], dur=1.2, prefix="+£", y=680, size=130),
         COINS(at=[1, 1.4], y0=780, y1=1180)]),
      S(["Use it for a first home up to the price cap, or after sixty, and there's no charge."],
        [CARDS([CARD("house", "first home", mark={"kind": "check", "at": 1.6}), CARD("clock", "age 60+", at=[0, 2.2], mark={"kind": "check", "at": 3.2})], w=260),
         FIG(y=1230, s=0.95, pose="up", ring=True)]),
      S(["Take it out for anything else, and you pay a twenty-five percent charge. That's the rule for most people."],
        [CAPS("any other withdrawal"), CNT(25, at=0.6, prefix="", suffix="%", size=180, c="red"), ICON("bag", y=860, s=2.0, at=0.4), CROWD(5, 2, y=1220, s=0.6)]),
      S(["And it's twenty-five percent of the total. Put in a hundred pounds, get a twenty-five pound bonus, and you get back ninety-three pounds seventy-five."],
        [BOX([{"text": "£100 + £25 BONUS = £125", "size": 54}, {"text": "-25% = £93.75", "size": 62, "c": "red"}], y=520),
         CNT(93.75, 125, at=[1, 1.0], dur=1.8, dec=2, y=900, size=130, c="red")], spots=SP),
      S(["So you lose the bonus, and six pounds twenty-five of your own money."],
        [CAPS("your own money lost"), CNT(6.25, at=0.4, dec=2, size=170, c="red"), FIG(y=1180, pose="shrug", ring=True)], twist=True, dings=[[0, 0.3]]),
      S(["The new twenty percent charge only applies if you buy a first home over the four hundred and fifty thousand pound price cap. It's a narrow change."],
        [T("ONLY OVER", y=380, size=80), T("£450,000", y=500, size=120, c="gold"), ICON("house", y=820, s=2.4, at=1.0),
         PILL("from 29 oct 2026", y=1060, at=[0, 4.0], inv=True)]),
      S(["There, twenty percent of one hundred and twenty-five is exactly twenty-five. You lose the bonus, not your own money."],
        [BARS([BAR("other withdrawals", 93.75, c="red", dec=2), BAR("home over cap", 100, at=[0, 2.5], c="green")], w=240, gap=120),
         CAPS("back from £125", y=330)], spots=[[330, 50], [750, 50]]),
      S(["Every other early withdrawal still costs twenty-five percent. And a new First Time Buyer ISA is due in April twenty twenty-nine."],
        [CAPS("still 25% for everything else"), STAIRS(n=8, at=0.5, dur=4.0), PILL("first time buyer isa · april 2029", y=520, at=[1, 0.5])]),
      Q("Do you have a Lifetime ISA? What are you saving it for?", "what's your lisa for?"),
     ])

# ---------- G31 rich vs looking rich (mindset) ----------
import math
r = 0.05 / 12
def fv(months): return sum(350 * (1 + r) ** (months - k) for k in range(1, months + 1))
yearly = [round(fv(12 * y)) for y in range(0, 21)]
spec("G31", "look_rich_or_be_rich", "Look Rich or Be Rich? Same Pay, Two Neighbours 🚗💷",
     "Illustration: £350 a month for 10 and 20 years, 5% a year growth, monthly compounding; ignores fees, tax and car running and repair costs. Not financial advice.",
     {"scene": 6, "lines": [{"text": "LOOK RICH", "size": 110}, {"text": "OR £143,862?", "c": "gold", "size": 110}]},
     [
      S(["Two neighbours. Same pay. One looks rich. The other is getting rich."],
        [DIV(), CAPS("looks rich", x=300, y=420), CAPS("gets rich", x=780, y=420), FIG(x=300, y=1050, s=1.0), FIG(x=780, y=1050, s=1.0, c="gold"),
         T("SAME PAY", y=1250, size=60, at=0)], spots=[[300, 60], [780, 60]]),
      S(["Neighbour one drives a new car on finance. Three hundred and fifty pounds a month. It looks great on the drive."],
        [ICON("car", y=520, s=2.6, at=0.3), CNT(350, at=[0, 3.2], suffix="/mo", y=820, size=130, c="red"), FIG(x=300, y=1220, s=0.85, pose="point")]),
      S(["Every few years, a new deal. New car, new payment. The payment never really ends."],
        [CARDS([CARD("car", "new car"), CARD("card", "new deal", at=[1, 0.2]), CARD("clock", "never ends", at=[1, 1.4], mark={"kind": "cross", "at": [1, 2.2]})]),
         LINE(1000)]),
      S(["Neighbour two keeps their old car, already paid off, and invests the same three hundred and fifty pounds a month.", "Not exciting. But it works quietly in the background."],
        [ICON("car", x=300, y=560, s=1.8, c="mid"), ICON("coin", x=780, y=560, s=1.8, at=[0, 3.0], c="gold"), PILL("invests £350 a month", y=820, at=[0, 4.0]),
         FIG(x=780, y=1220, s=0.9, c="gold", ring=True)]),
      S(["After ten years, neighbour one has paid forty-two thousand pounds in car payments.", "And at the end of a finance deal, they might hand the car back and own nothing."],
        [CAPS("car payments · 10 years"), CNT(42000, at=0.6, dur=1.6, size=160, c="red"), GRID(2, 5, 10, at=0.6, dur=2.6, y=880, cell=100, mark="cross", mc="red")]),
      S(["Neighbour two has put in the same forty-two thousand. At five percent a year, it's grown to fifty-four thousand, three hundred and forty-nine."],
        [CAPS("invested · 10 years"), CNT(54349, at=[1, 0.3], dur=1.8, size=150),
         CURVE(yearly[:11], at=0.4, dur=4.5, box=(160, 700, 920, 1160), head=False, xlabels=[[0, "year 0"], [1, "year 10"]])]),
      S(["Keep going for twenty years, and it's one hundred and forty-three thousand, eight hundred and sixty-two pounds."],
        [CAPS("invested · 20 years"), CNT(143862, 54349, at=0.4, dur=2.0, size=150), COINS(at=0.8, y0=720, y1=1180)],
        twist=True, spots=SP, dings=[[0, 2.0]]),
      S(["From the outside, neighbour one looks richer. Shiny car. But that money is gone.", "And neighbour two still has a car that gets them to work."],
        [BARS([BAR("spent on cars", 84000, c="red"), BAR("still yours", 143862, at=[1, 0.3], c="gold")]), CAPS("after 20 years", y=330)],
        spots=[[330, 50], [750, 50]]),
      S(["Rich isn't what you drive. It's what you keep."],
        [T("RICH IS WHAT", y=440, size=96), T("YOU KEEP", y=570, size=120, c="gold", at=[0, 1.6]), FIG(y=1150, s=1.1, hat="crown", ring=True)], spots=SP),
      Q("What's one thing you've bought just to look the part?", "be honest"),
     ])
