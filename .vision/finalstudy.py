from study import *
import csv
from PIL import Image
keys=['FL2','FR2','Rear','Roof','Low','Left','Right','RL','RR','Front','Back','UR','LL','LR','TopL','TopR','UL','Face','Llow','Rlow','FL','FR']
ids='A B C D E F G H I J K L M N P Q R S T U V W'.split()
names=['Front left','Front right','High rear','Overhead','Low front','Low left','Low right','High rear left','High rear right','Front high','Rear through panel','Spool side high','Left forward','Left rearward','Overhead left','Overhead right','Left high','Front far','Left low aft','Right low aft','Front left near','Front right near']
bars=[([-345,10,50],[-45,10,50]),([-355,35,50],[-355,335,50]),([-35,35,50],[-35,335,50]),([-345,366,50],[-45,366,50]),([-370,-26,-55],[-370,-26,-305]),([-20,-26,-55],[-20,-26,-305])]
poses=np.array([(x,y) for y in (0,25,75,125,175,225,250) for x in (0,25,75,125,175,225,250) if x>=16 or y>=25])
def sub(k):return [ids.index(i)for i in k]
def run():
 static={k:tri(*D[k]) for k in ['fixed','beam','head']}
 g=np.mgrid[0:251:5,0:251:5].T.reshape(-1,2)
 Q=np.c_[g+[-320,30.8],np.full(len(g),-213.35)]
 C=[];base=[];co=[]
 for key in keys:
  pos,t,h=cams[key];p,R,F=project(pos,t,h);view=(Q-p)@R.T
  base.append(np.all(abs(view[:,:2])<view[:,2:]*F,axis=1));C.append(p);co.append(np.all(abs(view[:,:2])<view[:,2:]*F*.85,axis=1))
 for b in bars:
  C.extend(np.linspace(*b,11))
 P=np.repeat(C,len(Q),axis=0);V=np.tile(Q,(len(C),1))-P
 def hit(sc,shift=0):
  r=cast(sc,P-shift,V)
  return (r['tfar']>.99999).reshape(len(C),-1)
 fixed=hit(static['fixed']);res=[];bc={};lights=[]
 for xy in poses:
  d=np.r_[xy-[125,122.451],0]
  if xy[1] not in bc:bc[xy[1]]=hit(static['beam'],[0,d[1],0])
  z=fixed&bc[xy[1]]&hit(static['head'],d)&hit(tri(*mobile(xy)))
  res.append(z[:len(keys)]&base);lights.append(z[len(keys):].reshape(6,11,-1).sum(1))
  print(xy,flush=True)
 np.savez('final',keys=keys,coords=poses,mask=res,lights=lights,co=co)
def reports():
 a=np.load('final.npz');m=a['mask'];ll=a['lights']
 def metric(k):
  c=m[:,sub(k)].sum(1);f=(c>0).mean(1)
  return [*np.round(np.array([min(f),np.mean(f),np.mean(c>=2),np.mean(c>=3),np.mean((m[:,sub(k)]&a['co'][sub(k)]).any(1))])*100,3),*poses[f.argmin()],int((c==0).sum())]
 with open(out/'Camera locations.csv','w')as file:
  w=csv.writer(file);w.writerow(['ID','Station','X mm','Y mm','Z mm','Aim X','Aim Y','Aim Z','Horizontal deg','Vertical deg','Down deg','Min visible %','Mean visible %'])
  for k,n,i in zip(keys,names,ids):
   p,t,h=cams[k];r=project(*cams[k])[1]
   w.writerow([i,n,*p,*t,h,round(np.degrees(2*np.arctan(.5625*np.tan(np.deg2rad(h/2)))),1),round(np.degrees(np.arcsin(-r[2,2])),1),*metric(i)[:2]])
 with open(out/'Sightlines.csv','w') as file:
  w=csv.writer(file);w.writerow(['Cameras','Worst pose %','Mean %','2+ views %','3+ views %','Mean central 85% frame %','Worst X','Worst Y','Missed points across poses'])
  for k in ids+['AB','ABC','ABD','ABCD','ABCDE','ABCDEF','ABCDEFG','CD','JD','ACD','AD','ABE','ABEF','DE','ADE','ABDE','ADEF','ABDEF']:
   w.writerow([k,*metric(k)]);print(k,metric(k))
 for k in [[0],[0,1,2,3],[0,1,2,3,4,5]]:
  q=(ll[:,k]>=3).sum(1);print(k,[(q>=n).mean()for n in [1,2,3]])
if __name__=='__main__':
 run();reports()
