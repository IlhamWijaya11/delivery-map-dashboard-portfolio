"""Synthetic shipment data for a fictional online retailer (Harborline Supply). No real company data."""
import json, numpy as np, pandas as pd
from pathlib import Path
root=Path(__file__).resolve().parent.parent; geo=json.loads((root/"data/us_states.json").read_text()); r=np.random.default_rng(11); N=16000
S=pd.DataFrame(geo["states"])[["name","lat","lon"]]; W=pd.DataFrame(geo["warehouses"])[["name","lat","lon"]]
# rough population weights in millions
pop=dict(zip(S.name,[5.1,.7,7.4,3.1,39,5.9,3.7,1,.7,23,11,1.4,2,12.6,6.9,3.2,2.9,4.5,4.6,1.4,6.2,7,10,5.7,2.9,6.2,1.1,2,3.2,1.4,9.3,2.1,19.6,10.8,.8,11.8,4.1,4.2,13,1.1,5.4,.9,7.1,30.5,3.4,.6,8.7,7.8,1.8,5.9,.6]))
p=np.array([pop[n] for n in S.name]); si=r.choice(len(S),N,p=p/p.sum())
def km(a,b,c,d):
    a,b,c,d=map(np.radians,(a,b,c,d)); return 12742*np.arcsin(np.sqrt(np.sin((c-a)/2)**2+np.cos(a)*np.cos(c)*np.sin((d-b)/2)**2))
D=np.array([[km(s.lat,s.lon,w.lat,w.lon) for w in W.itertuples()] for s in S.itertuples()]); near=D.argmin(1)
days=pd.date_range("2025-01-01","2025-12-31"); dw=np.where(days.month>=11,1.45,1.0)*np.where(days.dayofweek==6,.3,1); d=pd.DatetimeIndex(np.sort(r.choice(days,N,p=dw/dw.sum())))
wh=near[si].copy(); out=r.random(N)<np.array([.13,.12,.30])[wh]   # Reno runs out of stock most often
wh[out]=[r.choice([k for k in range(3) if k!=w]) for w in wh[out]]
dist=D[si,wh]; car=r.choice(3,N,p=[.42,.33,.25]); ex=r.random(N)<.22
t=1.25+dist/1000+np.array([0,.75,.2])[car]+r.gamma(1.6,.85,N)+np.where(np.isin(d.month,[1,12]),.45,0)
days_taken=np.maximum(1,np.where(ex,t*.42,t).round()).astype(int); rem=np.isin(S.name.to_numpy()[si],['Alaska','Hawaii']); prom=np.where(ex,2,5)+np.where(rem,np.where(ex,1,3),0)
cost=(4.2+dist/520+r.gamma(2,1.1,N))*np.array([1.12,.90,1.0])[car]*np.where(ex,1.9,1)
f=pd.DataFrame({"ShipmentID":[f"S{i+1:05d}" for i in range(N)],"ShipDate":d,"State":S.name.to_numpy()[si],"Warehouse":W.name.to_numpy()[wh],"NearestWarehouse":W.name.to_numpy()[near[si]],
"Carrier":np.array(["BlueRoute","SwiftParcel","NorthStar"])[car],"Service":np.where(ex,"Express","Standard"),"DistanceMiles":(dist*.621371).round().astype(int),"PromisedDays":prom,"ActualDays":days_taken,"ShippingCost":cost.round(2)})
f["IsLate"]=(f.ActualDays>f.PromisedDays).astype(int); f["Source"]=np.where(f.Warehouse==f.NearestWarehouse,"Nearest warehouse","Farther warehouse")
f.to_csv(root/"data/shipments.csv",index=False)
