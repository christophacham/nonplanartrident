from deck import *
import pickle,shapely as sh
t=tr.Trimesh(*pickle.load(open('obs.pkl','rb'))['02 Power'],process=False)
for y in [130,276]:
 p=t.section([0,1,0],[0,y,0])
 for a in p.discrete:
  b=np.array(sh.LineString(a[:,::2]).simplify(.03).coords)
  b=b[(b[:,0]>-216)&(b[:,0]<-188)]
  if len(b):print(y,b.round(2).tolist()[:45])
