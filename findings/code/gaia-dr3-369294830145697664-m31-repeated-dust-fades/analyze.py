"""Average brightness by period for Gaia DR3 369294830145697664, from brightness_history.csv.
100 = ZTF level Aug-Nov 2018; 0 = median ZTF level while dark (2019.05-2020.65 and 2024.2-2026.2)."""
import csv, math, os
H=list(csv.DictReader(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),"brightness_history.csv"))))
P=[("Jul 2018",2018.45,2018.56),("Aug-Nov 2018",2018.6,2018.93),("Dec 2018-Jan 2019",2018.95,2019.05),("Feb 2019-Aug 2020",2019.05,2020.65),("Sep-Dec 2020",2020.7,2020.96),
("Jun-Oct 2021",2021.4,2021.8),("May-Jul 2022",2022.35,2022.57),("Oct-Nov 2022",2022.75,2022.9),("Dec 2022",2022.92,2023.0),("May-Oct 2023",2023.35,2023.82),("Nov 2023-Jan 2024",2023.85,2024.02),("Feb 2024-Jan 2026",2024.1,2026.1),("May 2026",2026.3,2026.5)]
print("period,band,percent,error,photos")
for n,a,b in P:
    for f in "rg":
        v=[(float(r["percent"]),float(r["percent_error"])) for r in H if r["source"].startswith("ZTF") and r["band"]==f and a<=float(r["year"])<=b]
        if not v: continue
        w=[1/max(e,4)**2 for _,e in v]; m=sum(x*q for (x,_),q in zip(v,w))/sum(w)
        s=math.sqrt(sum((x-m)**2 for x,_ in v)/(len(v)-1)/len(v)) if len(v)>1 else 0
        print(f"{n},{f},{m:.0f},{max(s,1/math.sqrt(sum(w))):.0f},{len(v)}")
