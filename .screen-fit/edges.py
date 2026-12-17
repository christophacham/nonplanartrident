from fit import *
G=toglass(M['2727 Pi and display'])
print('glass',G.bounds)
print(np.round(np.unique(G.vertices[(G.vertices[:,0]>65) & (G.vertices[:,1]>-6),:2].round(3),axis=0),4)[::3])
def check(s):
 f=toglass(s)
 print('w cross sections')
 for w in [.46,.44,.001,-.52,-.699,-.701,-1.00,-1.3]:
  a=f.section([0,0,1],[0,0,w])
  print('w=',w)
  for v in a.discrete:
   t=v[(v[:,0]>=-72.5)&(v[:,0]<73.51)&(v[:,1]>=-95)&(v[:,1]<2)]
   if len(t): print(np.unique(t[:,:2].round(3),axis=0)[:16].T)
 print('x points from centre')
 for x in [0,55,68,70,71.5,71.95,72.28]:
  a=f.section([1,0,0],[x,0,0])
  print(x)
  for v in a.discrete:
   t=v[(v[:,2]>-2.3)&(v[:,2]<1.5)&(v[:,1]>=-95)&(v[:,1]<2)]
   if len(t): print(np.unique(t[:,1:].round(3),axis=0)[:20].T)
check(S)
