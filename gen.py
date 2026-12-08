import numpy as np, pandas as pd
rng=np.random.default_rng(42)
src={"Programmatic":["Amazon Ad Server (Sizmek)","StackAdapt","Google Display & Video 360"],
     "Paid Search":["Google Search Ads 360","Bing Ads (Microsoft Advertising)"],
     "Paid Social":["Facebook","LinkedIn Ads"],
     "Organic":["Organic (Google Analytics)"]}
names=["Business-focused zero tolerance architecture","Persistent 24/7 attitude","Integrated dedicated contingency","Profound intangible policy","Centralized modular throughput","Automated uniform software","Cross-platform static hierarchy","Networked value-added time-frame","Customer-centric holistic paradigm","Streamlined mobile synergy","Robust optimal initiative","Seamless global framework","Proactive scalable solution","Innovative real-time analytics","Visionary hybrid approach","Ergonomic next-gen interface"]
prof={"Programmatic":dict(imp=900,ctr=.0045,cpc=1.8,cvr=.03,vv=.25),
      "Paid Search":dict(imp=500,ctr=.045,cpc=2.6,cvr=.06,vv=0),
      "Paid Social":dict(imp=700,ctr=.012,cpc=1.4,cvr=.035,vv=.35),
      "Organic":dict(imp=400,ctr=.03,cpc=0,cvr=.04,vv=.05)}
camps=[];i=0
for ch,ss in src.items():
    for s in ss:
        for _ in range(2):
            camps.append((ch,s,names[i%len(names)]+("" if i<len(names) else " II")));i+=1
dates=pd.date_range("2022-01-01","2023-12-31")
rows=[]
for ch,s,c in camps:
    p=prof[ch]; scale=rng.uniform(.6,1.4)
    for d in dates:
        season=1+.25*np.sin((d.dayofyear/365)*2*np.pi*2+rng.uniform(-.3,.3))
        growth=1.15 if d.year==2023 else 1
        wk=.8 if d.weekday()>=5 else 1
        imp=max(0,int(rng.poisson(p["imp"]*scale*season*growth*wk)))
        clicks=int(rng.binomial(imp,min(.9,p["ctr"]*rng.uniform(.8,1.2))))
        spend=round(clicks*p["cpc"]*rng.uniform(.85,1.15),2)
        conv=int(rng.binomial(clicks,p["cvr"]*rng.uniform(.7,1.3)))
        vv=int(rng.binomial(imp,p["vv"])) if p["vv"] else 0
        rows.append([d.date(),ch,s,c,imp,clicks,spend,conv,vv])
df=pd.DataFrame(rows,columns=["date","channel","data_source","campaign","impressions","clicks","spend","conversions","video_views"])
df.to_csv("marketing_performance_2022_2023.csv",index=False)
print(len(df)); print(df.groupby([df.date.astype(str).str[:4],"channel"])[["impressions","clicks","spend","conversions"]].sum())
