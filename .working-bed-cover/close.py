from validate import *
a=loadparts()
fr,mo,mv=hardware()
def neardetail(obj,g):
 req=fcl.DistanceRequest(enable_nearest_points=True);res=fcl.DistanceResult()
 di=fcl.distance(obj,g,req,res)
 return "%.4f"%di, [np.round(p,3).tolist() for p in res.nearest_points]
staticbody=group(merge(a[:4]+fr+mo))
for m in [a[4]]+mv:
 o=group(mesh(m));shift(o,-110)
 print('new to fixed at low',neardetail(o,staticbody))
for n,c,v,t in get():
 if n in ['rear','fr','fl','plate']:continue
 v1=v[t];k=(v1.max(1)>[-272,320,-513]).all(1)&(v1.min(1)<[-186,413,-406]).all(1)
 if not k.any():continue
 sub=tm.Trimesh(v,t[k],process=False);sub.remove_unreferenced_vertices()
 m=group(merge([a[4]]+mv));shift(m,-110)
 r=neardetail(m,group(sub))
 if float(r[0])<6:print(n,c,r)
