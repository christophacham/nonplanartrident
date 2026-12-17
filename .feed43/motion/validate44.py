from cad44 import *
from scipy.optimize import minimize_scalar
m1=pickle.load(open('obs.pkl','rb'))
frm=Tree(m1[2])
def checkT(u):
 v=np.load('corner/sweep%d.npz'%u)
 lines=np.loadtxt('corner/sweep%d.csv'%u,delimiter=',',skiprows=1)
 for j in [np.argmin(lines[:-2,31]),len(lines)-3,len(lines)-2]:
  z=v['x'][j];ps=poles(z,v['xy'][j])[2]
  p=M@ps
  g,key,k=frm.gap(p,2.0)
  curve=BSpline(np.arange(-3,n+4),ps,3)
  f=lambda t: frm.gap(curve(t).reshape(1,3),2.)[0]
  r=minimize_scalar(f,bounds=(max(0,(k-3)/30),min(24,(k+3)/30)),method='bounded')
  print(u,lines[j,:2],key,k,g,r.fun,curve(r.x),flush=True)
for i in [0,2,3]:checkT(i)
