from wire import *
import pickle
db=pickle.load(open('../.working-loom/obs.pkl','rb'))
for k,(v,f) in db.items():
 if '6020 cooling' in k:
  print(k, np.r_[v.min(0),v.max(0)].round(2).tolist())
for key in ['FL1','FL3','FR1','FR3']:
 p=R[key][0][:3]
 h={}
 for k,(v,f) in db.items():
  if '6020 cooling' in k:
   lo=v.min(0);hi=v.max(0)
   h[k]=np.linalg.norm(np.clip(p,lo,hi)-p)
 print(key,net[key]['From Ref'],min(h.items(),key=lambda a:a[1]))
