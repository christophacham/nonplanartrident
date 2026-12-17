from fit import *
import pickle
def clearance():
 p=pickle.load(open('../Study/rendercache','rb'))
 plate=wrap(merge([m for (g,c),m in p.items() if g==0]))
 mounts=[];bases=[]
 for k in range(3):
  orig=world(model(k),k,bflat).translate((-195,-155.8,261.285))
  mounts.append(wrap(asmesh(orig)))
  bases.append(wrap(merge([m for (g,c),m in p.items() if g==4])))
 for k,o in enumerate(mounts):
  clear=[]
  for z in range(-104,116):
   o.setTranslation(np.array([0.,0.,z]))
   if not hit(o,bases[k]):clear.append(z)
  print('Z with no motor/screw/rail intersection',k,min(clear,default=None),max(clear,default=None),len(clear))
 error=np.zeros(3,int);counts=0
 for a in range(31):
  for d in range(0,360 if a else 1,5):
   r,t,b=pose(a,d);origin=t+85*r[:,1]-[195,155.8,-261.285]
   plate.setTransform(fcl.Transform(r,origin));counts+=1
   for k,o in enumerate(mounts):
    o.setTranslation(np.array([0.,0.,b[k,2]-bflat[k,2]]))
    if hit(o,plate):
     if not error[k]:print('contact',k,a,d)
     error[k]+=1
 print('pose count',counts,'intersections of moving bed, standoffs, balls with carriages',error)
if __name__=='__main__':clearance()
