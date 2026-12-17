from geometry import *
from clearance import asmesh,tm
def old(k):return cq.importers.importStep(str(HERE/'STEP parts'/(LABELS[k]+' carriage.step'))).val().Solids()[0]
def bbox(g):
 b=g.BoundingBox()
 return np.array([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax]).round(3)
def hw():
 q=cq.importers.importStep('../Study/v21.step').val().Solids()
 out=[]
 for k in range(3):
  a=[]
  for i in range(37):
   s=q[16+37*k+i].rotate((0,0,0),(1,0,0),-90).translate((195,-155.8,362.45)).translate(tuple(-np.r_[bflat[k,:2]-[195.,155.8],b0[k,2]+261.285])).rotate((0,0,0),(0,0,1),-TH[k])
   a.append(s)
  out.append(a)
 return out
if __name__=='__main__':
 for k,a in enumerate(hw()):
  for i,s in enumerate(a):
   if i<7 or i>26:print(k,i,bbox(s))
  print('ref',bbox(old(k)))
  for j,f in enumerate(a[0].Faces()):
   if f.geomType()=='PLANE' and f.Area()>75 and bbox(f)[0]<-26:
    print(j,int(f.Area()),bbox(f))
