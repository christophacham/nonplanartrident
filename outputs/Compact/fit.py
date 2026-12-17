from redesign import *
from clearance import *
def model(k):return cq.importers.importStep('C'+str(k)+'.step').val().Solids()[0]
def hardware(a,k,n):
 print('Contact check',k,flush=True)
 for i,s in enumerate(a):
  if 0<i<6 or 7<=i<15 or 27<=i:
   print(i,round(s.distance(n),4),round(s.intersect(n).Volume(),3),flush=True)
 if k==2:
  base=one(box(-107,-60,-10,10,5,16.4).fuse(box(-107,-94.2,-9.8,9.8,14,54)))
  print('stand',base.intersect(n).Volume())
def cylinders(org):
 for f in org.Faces():
  if f.geomType()=='CYLINDER' and f.Area()>8 and bbox(f)[0]<-34 and bbox(f)[3]>-84:
   print('cyl',bbox(f),np.round(f._geomAdaptor().Cylinder().Axis().Location().Coord(),2),round(f._geomAdaptor().Cylinder().Radius(),2))
if __name__=='__main__':
 import sys
 cad=hw()
 for i in sys.argv[1:]:
  k=int(i);hardware(cad[k],k,model(k))
