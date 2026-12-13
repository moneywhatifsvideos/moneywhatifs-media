"""All numbers for G32-G45 (week of 14 Dec 2026). Run: python3 calc.py"""
import json
def pmt(P, r, years):
    i = r/100/12; n = years*12
    return P*i/(1-(1+i)**-n)
def bal(P, r, years, months):
    i = r/100/12; m = pmt(P, r, years)
    return P*(1+i)**months - m*((1+i)**months-1)/i
R = {}
# G32: 5-year fix Dec 2021 (Moneyfacts avg 2.64%) ends Dec 2026; new 5-yr avg 5.98%, 2-yr 5.97%
P=200000; m0=pmt(P,2.64,25); b5=bal(P,2.64,25,60); m1=pmt(b5,5.98,20); m1b=pmt(b5,5.97,20)
R["G32"]=dict(pay_old=m0, balance_after5=b5, pay_new_598=m1, pay_new_597=m1b, jump=m1-m0, jump_year=(m1-m0)*12,
  pay_old_on_new_bal_check=pmt(b5,2.64,20), int_first_year_new=b5*0.0598)
# G33: BNPL Christmas: PwC £428 per adult split in 3
R["G33"]=dict(third=428/3, three_plans=3*428/3)
# G34: 60% trap £100k -> £110k, England 2026-27
def tax_eng(g):
    pa = max(0, 12570 - max(0, g-100000)/2)
    t=0; taxable=max(0,g-pa)
    b1=37700; b2=125140
    # basic band 37,700; higher up to 125,140 of gross; additional above 125,140
    basic=min(taxable,b1); t+=basic*0.20
    higher=max(0,min(g,125140)-pa-b1) if g>pa else 0; t+=higher*0.40
    add=max(0,g-125140); t+=add*0.45
    return t
def ni(g):
    return max(0,min(g,50270)-12570)*0.08+max(0,g-50270)*0.02
def sl2(g, thr=29385): return max(0,g-thr)*0.09
for g in (100000,110000,125140):
    R.setdefault("G34",{})[g]=dict(tax=tax_eng(g),ni=ni(g),sl=sl2(g))
a,b=R["G34"][100000],R["G34"][110000]
R["G34"]["extra_tax"]=b["tax"]-a["tax"]; R["G34"]["extra_ni"]=b["ni"]-a["ni"]
R["G34"]["keep"]=10000-(b["tax"]-a["tax"])-(b["ni"]-a["ni"])
R["G34"]["keep_with_sl"]=R["G34"]["keep"]-900
R["G34"]["eff_rate"]=1-R["G34"]["keep"]/10000
R["G34"]["eff_rate_sl"]=1-R["G34"]["keep_with_sl"]/10000
# G35: £297,055 Lloyds avg; BoE quoted Oct 2026 2yr fix 75% 5.39%, 95% 5.88%
H=297055
l95=H*0.95; l75=H*0.75
p95=pmt(l95,5.88,25); p75=pmt(l75,5.39,25); p95_at_539=pmt(l95,5.39,25)
R["G35"]=dict(dep5=H*0.05, dep25=H*0.25, loan95=l95, loan75=l75, pay95=p95, pay75=p75, gap=p95-p75,
  gap_from_rate=p95-p95_at_539, gap_from_size=p95_at_539-p75, int2y_95=sum([0]),)
def interest_first(P,r,years,months):
    return pmt(P,r,years)*months-(P-bal(P,r,years,months))
R["G35"]["int2y_95"]=interest_first(l95,5.88,25,24); R["G35"]["int2y_75"]=interest_first(l75,5.39,25,24)
# G36: split bills: take-home England 2026-27
def takehome(g): return g-tax_eng(g)-ni(g)
t1=takehome(25000); t2=takehome(50000); bills=2000*12
share1=t1/(t1+t2)
R["G36"]=dict(th25=t1, th50=t2, th25m=t1/12, th50m=t2/12, bills_m=2000,
  left_5050_1=(t1/12-1000), left_5050_2=(t2/12-1000),
  pay_prop_1=2000*share1, pay_prop_2=2000*(1-share1), left_prop_1=t1/12-2000*share1, left_prop_2=t2/12-2000*(1-share1), share1=share1,
  pct_5050_1=1000/(t1/12), pct_5050_2=1000/(t2/12), pct_prop=2000/((t1+t2)/12))
# G37: SA penalties on £2,000 bill, filed and paid 12 months late (illustration)
owed=2000
late_file=100+900+max(300,0.05*owed)+max(300,0.05*owed)
late_pay=3*0.05*owed
interest=owed*0.08  # ~1 year at 8% simple approx (daily simple interest on unpaid)
R["G37"]=dict(late_file_3m=100, daily_max=900, six=max(300,0.05*owed), twelve=max(300,0.05*owed), late_file_total=late_file,
   late_pay_total=late_pay, interest_1y=interest, total=late_file+late_pay+interest, filing_on_zero=100+900+300+300)
# G38: savings tax 24% from Apr 2027: £50k at 4.59% 1-yr fix vs ISA, basic-rate PSA £1,000
i50=50000*0.0459
R["G38"]=dict(interest=i50, taxable=i50-1000, tax_now=(i50-1000)*0.20, tax_2027=(i50-1000)*0.24, extra=(i50-1000)*0.04,
  isa20_int=20000*0.0459, outside30_int=30000*0.0459, outside30_tax27=max(0,30000*0.0459-1000)*0.24,
  breakeven_basic=1000/0.0459, breakeven_higher=500/0.0459, higher_tax27=(i50-500)*0.44)
# G39 house prices: Lloyds £297,055 vs Nationwide £273,104
R["G39"]=dict(gap=297055-273104, lloyds_m=297055*0.002, lloyds_y=297055*0.007/(1-0.007))
# G40 £1 a day: 365/yr, 20 years, monthly deposits approx: use annual deposit at start of year compounding
def fv_annual(dep, r, years): return sum(dep*(1+r)**(years-k) for k in range(years))
def fv_daily(r_annual, years):  # £1/day, deposit monthly £365/12, compounded monthly
    i=r_annual/12; m=365/12; return sum(m*(1+i)**(years*12-k) for k in range(years*12))
R["G40"]={f"{r}":fv_daily(r/100,20) for r in (0,2.68,4.59,7)}
R["G40"]["paid_in"]=365*20
R["G40"]["1yr"]={f"{r}":fv_daily(r/100,1) for r in (2.68,4.59)}
# G41 petrol: RAC Nov; latest PetrolPrices 13 Dec
R["G41"]=dict(fall=171.89-155.69, tank_old=55*1.7189, tank_new=55*1.5569, saved=55*(1.7189-1.5569),
  dsl_fall=198.61-188.60, dsl_tank_old=55*1.9861, dsl_tank_new=55*1.8860,
  latest_p=55*1.500, latest_d=55*1.835, gap_latest=55*(1.835-1.500), gap_pence=183.5-150.0,
  since_oct_p=55*(1.7189-1.500))
# G42 BoE: tracker at Bank Rate + 1: 5.00% vs 5.25% on £200k 25y; saver £10k +0.25%
R["G42"]=dict(p5=pmt(200000,5.0,25), p525=pmt(200000,5.25,25), diff=pmt(200000,5.25,25)-pmt(200000,5.0,25),
  saver=10000*0.0025, fix597=pmt(200000,5.97,25))
# G43 FCA FLS 2024
R["G43"]=dict(under1000=10+21, with1000=100-31)
# G44 Christmas: £99.59 +54% in 10y -> 2016 approx; 750->500g
R["G44"]=dict(dinner_2016=99.59/1.54, less=1-500/750, per_gram_if_same_price=750/500-1, food_10y=144.6/98.6-1)
# G45 2027 reset: cap £2,166 vs £1,723 = +443 (37/month); NLW £13.21 x 37.5 x 52
R["G45"]=dict(cap_rise=2166-1723, cap_month=(2166-1723)/12, nlw_year=13.21*37.5*52, trading=3000)
print(json.dumps(R, indent=1, default=lambda x: round(x,2)))
json.dump(R, open("/home/claude/moneywhatifs-media/runs/2026-12-13/calc.json","w"), indent=1)
