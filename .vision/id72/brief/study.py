from model import *
def stock(i):
 return cq.Shape.importBrep('../../../.work-bed-select/cache/s%d.brep'%i).translate((.0003,0,3.35))
def compare():
 # The layer in which the old interface lives is fixed. Drop to a common level to check X/Y registration.
 stockxy=np.array([stock(i).Center().toTuple() for i in [26,86,46]])
 actual=np.array([stock(i).Center().toTuple()for i in [149,150,151]])[:,:2]
 fp,centre=features(250);piv=np.array(fp)+shift[:2];seat=np.array(centre)+shift[:2]
 print('stock',stockxy.round(3),'piv',piv,'hole delta',seat-actual)
 print('delta',piv-stockxy[:,:2],np.linalg.norm(piv-stockxy[:,:2],axis=1))
 assert abs(seat-actual).max()<.001
 parts=[]
 for j,(q,s)in enumerate(zip(stockxy,seat)):
  # Original R2 GE5C solids, no made-up joint in extra gap.
  for k in [0,1]:
   parts.append((['FL','FR','Rear'][j]+[' bearing ball',' bearing ring'][k],stock([25,85,45][j]+k),'DC513A'))
  parts.append((['FL','FR','Rear'][j]+' bed stand-off',stock(149+j),'1CB3A5'))
 for tag,ps in zip(['20K DoubleT 250 - drawing study','20S Sensor 250 - photo study'],kits()):
  asm(tag,ps)
  asm('XY check - '+tag,ps+parts)
  for i,q in enumerate(piv):
   for rr,z,ht in [(5.99,-237,9),(7,-234,4)]:
    v=ps[0][1].intersect(disk(q,rr,z,ht)).Volume()
    assert v<0.0001,(tag,i,v)
  for i,(_,p,c) in enumerate(ps):
   for nm,y,cl in ps[:i]:
    assert p.intersect(y).Volume()<.0001
  print(tag,ps[0][1].Volume(),flush=True)
if __name__=='__main__':compare()
