"""Read the shipment CSV and state shapes, then write the self-contained dashboard (index.html)."""
import json, pandas as pd
from pathlib import Path
root=Path(__file__).resolve().parent.parent
f=pd.read_csv(root/"data/shipments.csv",parse_dates=["ShipDate"]); geo=json.loads((root/"data/us_states.json").read_text())
S=[s["name"] for s in geo["states"]]; W=[w["name"] for w in geo["warehouses"]]; C=sorted(f.Carrier.unique()); V=["Standard","Express"]
band=pd.cut(f.DistanceMiles,[-1,499,999,1499,1e9],labels=False)
cols=[f.ShipDate.dt.month-1,f.State.map(S.index),f.Warehouse.map(W.index),f.Carrier.map(C.index),f.Service.map(V.index),(f.Source=="Farther warehouse").astype(int),f.IsLate,f.ActualDays,(f.ShippingCost*100).round().astype(int),band]
d=dict(states=[{k:s[k] for k in("name","path","xy")} for s in geo["states"]],warehouses=[{k:w[k] for k in("name","xy")} for w in geo["warehouses"]],carriers=C,services=V,bands=["Under 500","500-999","1,000-1,499","1,500+"],rows=list(zip(*(c.astype(int).tolist() for c in cols))))
(root/"index.html").write_text((root/"scripts/template.html").read_text(encoding="utf-8").replace("/*DATA*/",json.dumps(d,separators=(",",":"))),encoding="utf-8")
