"""All numbers for G46-G59 (week of 21-27 Dec 2026). Run: python3 calc.py -> calc.json"""
import json
def pmt(P, r, years):
    i = r / 100 / 12; n = years * 12
    return P * i / (1 - (1 + i) ** -n)
def bal(P, r, years, months):
    i = r / 100 / 12; m = pmt(P, r, years)
    return P * (1 + i) ** months - m * ((1 + i) ** months - 1) / i
R = {}
# G46 savings vs inflation: £10k, easy access 2.72% (Moneyfacts 17 Dec), CPI 3.6% (Nov), BoE ~4% mid-2027
S = 10000
R["G46"] = dict(interest=S * 0.0272, keep_up_36=S * 0.036, keep_up_40=S * 0.04, loss_36=S * (0.036 - 0.0272), loss_40=S * (0.04 - 0.0272),
                real_value_36=S * 1.0272 / 1.036, real_value_40=S * 1.0272 / 1.04,
                five_years_272=S * 1.0272 ** 5, five_years_prices_36=S * 1.036 ** 5,
                five_real_36=S * (1.0272 / 1.036) ** 5)
# G47 Lifelong Learning Entitlement: £39,160, 9% above £25,000, interest RPI (4.5% Nov 2026 RPI, illustration), median FT £39,300 (ONS 2025)
L, thr, sal, rpi = 39160, 25000, 39300, 4.5
rep = 0.09 * (sal - thr)
b = L; yrs_to_peak = None; hist = []
for y in range(1, 41):
    b = b * (1 + rpi / 100) - rep; hist.append(round(b))
R["G47"] = dict(repay_year=rep, repay_month=rep / 12, interest_year1=L * rpi / 100, growth_year1=L * rpi / 100 - rep,
                bal_after_10=hist[9], bal_after_40=hist[39], total_repaid_40=rep * 40, repay_on_30k=0.09 * (30000 - thr), repay_on_50k=0.09 * (50000 - thr))
# G48 twins: 8.8% vs 20% of take-home. Illustration: £2,000 a month take-home, 4% a year, monthly compounding
th = 2000; r = 0.04 / 12
def fv(m, n): return m * ((1 + r) ** n - 1) / r
a, bb = th * 0.088, th * 0.20
R["G48"] = dict(a_month=a, b_month=bb, a_10=fv(a, 120), b_10=fv(bb, 120), a_30=fv(a, 360), b_30=fv(bb, 360),
                gap_30=fv(bb, 360) - fv(a, 360), a_paid_30=a * 360, b_paid_30=bb * 360, extra_month=bb - a, extra_day=(bb - a) * 12 / 365)
# G49 one extra hour a week at £13.21 (NLW from Apr 2027), basic-rate tax 20% + employee NI 8% (assumes above allowance, below £50,270)
w = 13.21
gross = w * 52; net = gross * (1 - 0.28)
R["G49"] = dict(gross_year=gross, net_year=net, net_week=net / 52, net_10y=net * 10, fv10_4pct=(net / 12) * (((1 + 0.04 / 12) ** 120 - 1) / (0.04 / 12)),
                hours_year=52, days_8h=52 / 8)
# G50 1p a day challenge 2027 (365 days)
pennies = sum(range(1, 366))
dec = sum(range(335, 366)); jan = sum(range(1, 32)); h1 = sum(range(1, 182))
R["G50"] = dict(total=pennies / 100, last_day=3.65, jan=jan / 100, dec=dec / 100, first_half=h1 / 100, second_half=(pennies - h1) / 100,
                reverse_jan=sum(range(335, 366)) / 100, avg_week=pennies / 100 / 52, day_100=1.00)
# G51 fix 2 vs 5 years: £200k, 25 years. 2-yr 5.97%, 5-yr 5.98% (Moneyfacts Dec 2026). After 2 years, remortgage at 4.5% or 7% (illustration)
P = 200000
p2 = pmt(P, 5.97, 25); p5 = pmt(P, 5.98, 25); b2 = bal(P, 5.97, 25, 24)
lo, hi = pmt(b2, 4.5, 23), pmt(b2, 7.0, 23)
R["G51"] = dict(pay2=p2, pay5=p5, diff_month=p5 - p2, bal_after_2=b2, pay_if_45=lo, pay_if_7=hi,
                yrs3_5_saving_if_45=(p5 - lo) * 36, yrs3_5_cost_if_7=(hi - p5) * 36, swing=hi - lo)
# G52 Christmas £428 on a card at 36.0% APR (Moneyfacts Jun 2026), paying £25 a month vs 0% balance transfer with 2.48% fee
debt = 428; apr = 0.36; mr = (1 + apr) ** (1 / 12) - 1
b = debt; m = 0; paid = 0
while b > 0:
    b = b * (1 + mr); pay = min(25, b); b -= pay; paid += pay; m += 1
fee = debt * 0.0248
R["G52"] = dict(monthly_rate=mr * 100, months=m, paid=paid, interest=paid - debt, first_month_interest=debt * mr, bt_fee=fee,
                bt_months=-(-(debt + fee) // 25), bt_total=debt + fee)
# G53 BBC: £180 licence (from Apr 2026) vs £150 levy (2028), £100 basic tier
R["G53"] = dict(saving=180 - 150, per_month=150 / 12, per_day=150 / 365, now_per_day=180 / 365, basic_saving=180 - 100, non_payers_share=100 - 80)
# G54 rail: 60p a mile cap; example distances (illustration)
R["G54"] = dict(cap_100=0.60 * 100, cap_200=0.60 * 200, cap_250=0.60 * 250)
# G55 Boxing Day: £150 coat at 50% off; Barclays 2025 £253 per shopper
R["G55"] = dict(price=150, sale=75, spent_pct=50, ten_years=253 * 10)
# G56 unwanted gifts: survey figures only
# G57 house: £300,000 median England home, £39,300 median FT earnings (ONS 2025), 7.6x
R["G57"] = dict(ratio=300000 / 39300, deposit10=30000, deposit_months_500=30000 / 500, deposit_years_500=30000 / 500 / 12,
                deposit_vs_pay=30000 / 39300, wales_ratio=213000 / 35800)
# G58 January you: £428 PwC per adult; fund for next Christmas
R["G58"] = dict(per_month=428 / 12, per_week=428 / 52, per_day=428 / 365)
# G59 £100 payment vs cap rise
R["G59"] = dict(cover_pct=100 / 443 * 100, days_of_energy=100 / (2166 / 365), per_day_new=2166 / 365, per_day_old=1723 / 365)
json.dump(R, open("calc.json", "w"), indent=1)
for k, v in R.items():
    print(k, {kk: (round(vv, 2) if isinstance(vv, float) else vv) for kk, vv in v.items()})
