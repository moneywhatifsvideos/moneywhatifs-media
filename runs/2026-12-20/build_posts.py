import json, glob, os
S = os.path.expanduser("~/media/engine/specs")
HERE = os.path.dirname(os.path.abspath(__file__))
def spec(code): return json.load(open(glob.glob(f"{S}/{code}_*.json")[0]))
P = []
def add(when, code, typ, desc_hook, question, hashtags, tags, footnote=None):
    sp = spec(code); fn = footnote or sp["footnote"]
    data = typ == "Data"
    desc = f"{desc_hook}\n\n{question} 👇\n\n{'Source: ' if data else ''}{fn}\n\n{hashtags}"
    P.append(dict(when=when, code=code, slug=sp["slug"], type=typ, title=sp["title"], description=desc, tags=tags,
                  tiktok_aigc=not data, platforms="YouTube + TikTok"))

add("Mon 21 Dec 10:00", "D21", "Data", "£100 of train fares in January 1987 would cost about £543 now. The same £100 of shopping? About £424 🚆", "What's your commute, and what does it cost you?", "#data #uk #trainfares #rail #costofliving",
    ["train fares uk", "rail fares", "rpi", "cost of living", "uk data", "train tickets"],
    footnote="ONS RPI rail fares index (DOCW) and RPI all items index (CHAW), Jan 1987 = 100. Annual averages 1987-2025 plus November 2026.")
add("Mon 21 Dec 16:00", "G46", "What If", "At today's average easy access rate of 2.72%, £10,000 earns £272 in a year. Prices are rising 3.6%, so it buys less 🏦", "What rate is your easy access account paying right now?", "#savings #inflation #uk #money #whatif",
    ["savings rates uk", "inflation", "easy access savings", "moneyfacts", "real interest rate", "what if"])
add("Mon 21 Dec 19:00", "G53", "Trending", "Under government plans, the TV licence (£180) is set to be replaced by a £150 National Media Licence for households from 2028, with a £100 basic tier still under consultation 📺", "Do you pay the TV licence now? Would you pay £150 for the BBC?", "#tvlicence #bbc #uk #money #news",
    ["tv licence", "bbc licence fee", "national media licence", "bbc charter", "uk news", "money"])
add("Tue 22 Dec 10:00", "G47", "What If", "Borrow the full £39,160 Lifelong Learning Entitlement and repay 9% above £25,000. On a typical salary, the interest can outrun your repayments at first 🎓", "Would you borrow to retrain in your thirties or forties? What would you study?", "#studentloans #lifelonglearning #uk #money #whatif",
    ["lifelong learning entitlement", "student loan plan 5", "student finance 2027", "adult learning", "student loans uk", "what if"])
add("Tue 22 Dec 16:00", "G54", "Trending", "Long-distance anytime train tickets will be capped at 60p a mile. Brighton to Manchester: £97 cheaper, says the government 🚆", "What's the most you've ever paid for a train ticket? Where were you going?", "#trains #rail #uk #money #news",
    ["rail fare cap", "60p a mile", "great british railways", "train tickets uk", "anytime fares", "money"])
add("Tue 22 Dec 19:00", "D22", "Data", "Finance and business services pay £1,022 a week on average. Distribution, hotels and restaurants: £510. That gap has tripled since 2000 💼", "What do you do for work, and is it above average?", "#data #uk #salary #jobs #pay",
    ["which sector pays most", "average weekly earnings", "uk salaries", "pay by sector", "uk data", "jobs"],
    footnote="ONS Average Weekly Earnings, total pay, seasonally adjusted, Great Britain, £ a week (series K5C4, K5CD, K5CA, KAB9, KAD8, K5CG). Broad sectors only; public sector excludes financial services. Annual averages 2000-2025; end figures October 2026. Not adjusted for inflation.")
add("Wed 23 Dec 10:00", "G55", "Trending · Money mindset", "50% off doesn't mean you saved 50%. It means you spent 50%. Here's the Boxing Day maths 🛍️", "What's the best Boxing Day bargain you've ever got? Did you actually use it?", "#boxingday #sales #moneymindset #uk #shopping",
    ["boxing day sales", "money mindset", "saving money", "sales trap", "christmas spending", "personal finance"])
add("Wed 23 Dec 16:00", "D23", "Data", "Rents were 4 times higher in 2025 than in 1988. Prices overall: 2.8 times. And rents are pulling ahead again 🏠", "What do you pay in rent, and where?", "#data #uk #rent #renting #housing",
    ["uk rents", "rent increases", "renting uk", "cpi rents", "uk data", "housing"],
    footnote="ONS CPI index 04.1 actual rents for housing (D7CE) vs CPI all items (D7BT), annual averages 1988-2025 plus November 2026, rebased so 1988 = 100. Covers all tenants, private and social.")
add("Wed 23 Dec 19:00", "G48", "What If", "UK households save about £8.80 of every £100 of income, including pensions. Two twins on the same pay: one saves 8.8%, one saves 20%. After 30 years they're £155,000 apart 💷", "Roughly what share of your pay do you save? No judgement.", "#saving #uk #money #compoundinterest #whatif",
    ["how much to save", "saving ratio uk", "save 20 percent", "compound interest", "money habits", "what if"])
add("Thu 24 Dec 10:00", "D24", "Data", "On ONS's quality-adjusted measure, £100 of TVs in 1996 cost £12 in 2025. £100 of sweets and chocolate: £273. What happened to Christmas prices 🎄", "What's the one thing you'd never cut at Christmas?", "#data #uk #christmas #prices #inflation",
    ["christmas prices", "inflation uk", "price of tvs", "chocolate prices", "uk data", "cpi"],
    footnote="ONS CPI indices: sugar, jam, chocolate & confectionery (D7DC); all items (D7BT); printed matter & stationery (D7FM); alcoholic beverages (D7CA); games, toys & hobbies (D7FF); TVs, audio & video (D7EN). Quality-adjusted price indices (like-for-like, not the cash price of a typical item), annual averages, rebased so 1996 = £100.")
add("Thu 24 Dec 16:00", "G49", "What If", "One extra hour a week on the new £13.21 minimum wage is about £495 a year after tax. Here's what that becomes ⏰", "If you had one spare hour a week, would you work it or keep it?", "#money #minimumwage #uk #saving #whatif",
    ["national living wage 2027", "extra hours", "take home pay", "saving money", "side hustle uk", "what if"])
add("Thu 24 Dec 19:00", "G56", "Trending", "An estimated 75 million Christmas presents were unwanted last year. 46% of us got at least one 🎁", "What's the worst present you've ever been given? Be kind.", "#christmas #gifts #uk #money #christmas2026",
    ["unwanted gifts", "christmas presents", "returns", "regifting", "christmas 2026", "money"])
add("Fri 25 Dec 10:00", "G50", "What If", "Save 1p on 1 January, 2p on the 2nd, all the way to 31 December: £667.95. Or do it backwards 🪙", "Forwards or backwards? And what would you spend it on?", "#savingschallenge #1pchallenge #uk #money #newyear",
    ["1p saving challenge", "penny challenge", "savings challenge 2027", "new year money", "saving money", "what if"])
add("Fri 25 Dec 16:00", "G57", "Trending · Money mindset", "In England, the typical home costs 7.6 times typical full-time pay. If you're renting at 30, that's maths, not a flaw 🏠", "How old were you when you bought your first home? Or are you still saving?", "#moneymindset #firsttimebuyer #uk #houseprices #renting",
    ["house price to earnings", "first time buyer", "housing affordability", "money mindset", "renting uk", "ons"])
add("Fri 25 Dec 19:00", "D25", "Data", "A loaf cost 44p in 1987 and 140p in 2024. Prices overall rose faster than bread, milk, eggs and sugar 🛒", "What did a loaf cost when you were a kid?", "#data #uk #prices #thenvsnow #shopping",
    ["price of bread", "then vs now prices", "shopping prices uk", "inflation", "uk data", "rpi average prices"],
    footnote="ONS RPI average prices: white sliced bread 800g (CZOH), pasteurised milk per pint (CZNT), eggs size 4 per dozen (CZNU), granulated sugar per kg (CZNN), 20 king size cigarettes (CZMP). Annual averages 1987-2024 (eggs to 2021); ONS discontinued these series.")
add("Sat 26 Dec 10:00", "G58", "Trending · Money mindset", "55% of Brits started last January in debt because of Christmas. Christmas lands on the same date every year. Your budget can too 💳", "How long does it take you to recover from Christmas? Be honest.", "#moneymindset #christmas #january #uk #budgeting",
    ["christmas debt", "january budget", "money mindset", "christmas savings", "budgeting uk", "personal finance"])
add("Sat 26 Dec 16:00", "D26", "Data", "Since 1988, education costs rose 11.7 times. Clothes got cheaper. Guess what came second 📈", "What's gone up most for you?", "#data #uk #inflation #prices #costofliving",
    ["what got more expensive", "inflation uk", "cpi divisions", "cost of living", "uk data", "prices since 1988"],
    footnote="ONS CPI division indices D7BT-D7C6 (all items and divisions 01-03, 05-11), annual averages 1988-2025, rebased so 1988 = £100. The housing, water and energy division is not shown.")
add("Sat 26 Dec 19:00", "G51", "What If", "The average 2-year fix is 5.97% and the 5-year 5.98%. Same price today, very different bet on 2029 🏠", "Two-year fix or five-year fix? What did you go for, and why?", "#mortgage #uk #remortgage #money #whatif",
    ["2 year vs 5 year fix", "fixed rate mortgage", "remortgage 2027", "mortgage rates uk", "moneyfacts", "what if"])
add("Sun 27 Dec 10:00", "D27", "Data", "Public sector regular pay averages £756 a week, private £699. Since 2000 both have grown about 2.4 times 💼", "Public or private: which are you, and which pays better in your job?", "#data #uk #pay #publicsector #jobs",
    ["public vs private pay", "public sector pay", "average weekly earnings", "uk salaries", "uk data", "jobs"],
    footnote="ONS average weekly earnings, regular pay excluding bonuses and arrears, seasonally adjusted, Great Britain: public sector (KAJ5) vs private sector (KAJ2). Annual 2000-2025 plus October 2026. Public sector includes public-sector financial services. Averages cover different mixes of jobs.")
add("Sun 27 Dec 16:00", "G52", "What If", "Put £428 of Christmas on a 36% card and pay £25 a month: 23 months and £145 of interest 🎄💳", "Did Christmas go on a card this year? How long will it take you to clear it? No judgement.", "#creditcard #debt #christmas #uk #whatif",
    ["credit card interest", "christmas debt", "balance transfer", "apr", "debt uk", "what if"])
add("Sun 27 Dec 19:00", "G59", "Trending", "£100 towards energy from 4 January for council tax bands A–D in England. Here's who gets it and how 💡", "Has your council been in touch about the £100 yet? What band are you in?", "#energybills #uk #money #counciltax #news",
    ["£100 energy payment", "household energy payment", "council tax band", "energy bills 2027", "uk news", "money"])
json.dump(P, open(f"{HERE}/posts.json", "w"), indent=1, ensure_ascii=False)
print(len(P))
