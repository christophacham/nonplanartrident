from wire import *
import pickle
def load():
 db=pickle.load(open('../.working-loom/obs.pkl','rb'))
 aux=pickle.load(open('../.working-wire-motion/actual.pkl','rb'))
 db.update({k:v for k,v in aux.items() if k.startswith(('fan','cpap'))})
 return db
if __name__=='__main__':
 db=load()
 for k,(v,f) in db.items():
  l=v.min(0);h=v.max(0)
  if l[2]>-390 or h[2]<-555:continue
  if (l[0]< -355 and l[1]<272 and h[1]>220) or (h[0]>-45 and l[1]<136 and h[1]>90) or (l[0]<-55 and h[0]>-180 and h[1]>343):
   print(k[:36],np.r_[l,h].round(1))
