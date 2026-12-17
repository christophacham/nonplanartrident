from r2 import *
def loc(g,k):
 return unplace(move(g,*(-CENTER[:2]),0),k)
if __name__=='__main__':
 for k in [0,1,2]:
  g=loc(install(k),k)
  print(k,round(g.Volume()),bbox(g), loc(tube(*NUT[k],0,1,1),k).Center())
  for i,(n,h,c) in enumerate(group(k)):
   if i in (1,2,3,4,17,18,19,20,21,30):print(n,bbox(loc(h,k)))
  print('Root faces')
  for f in g.Faces():
   if f.Area()>100 and f.geomType()=='PLANE':print(int(f.Area()),bbox(f),np.round(f.normalAt().toTuple(),2))
  g.exportBrep(f'o{k}.brep')
