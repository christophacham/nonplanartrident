import numpy as np,pickle
g=pickle.load(open("obs.pkl","rb"))
for k,(v,f)in g.items():
 if k.startswith(('3452','3148','4029','3347','3210','2846','2822','2245','2903','2775','2592','0035','0033','3104','3704','7407','2785','2790','955','928','993','2800','2774')):print(k[:6],v.min(0).round(3),v.max(0).round(3))
