from corebed import *
from scipy.spatial.transform import Rotation
data=[
('HB','L','TF','HEATER','#B97850','Heater to thermal fuse'),
('TF','FEED','WL','HEATER','#B97850','Thermal fuse to line WAGO'),
('HB','N','WN','HEATER','#1675CF','Heater to neutral WAGO'),
('PLATE','STUD','WPE','PLATE','#37B538','Bed ring to PE WAGO'),
('NTC','A','BED','TA','#53CC50','Thermistor A to B01'),
('NTC','B','BED','TB','#53CC50','Thermistor B to B02'),
('WPE','LOOM','BED','PE','#37B538','PE WAGO to A34'),
('WN','LOOM','BED','N','#1675CF','Neutral WAGO to A33'),
('WL','LOOM','BED','L','#B97850','Line WAGO to A32')]
codes=['A34','A33','A32','B01','B02']
def unit(v):return v/np.linalg.norm(v)
def controls(pts):
 v=np.array(pts).astype(float)
 out=[[0,*v[0],0]]
 for i,(a,b,c)in enumerate(zip(v,v[1:],v[2:])):
  u=b-a;w=c-b
  t=math.acos(np.clip(unit(u)@unit(w),-1,1))/2
  if t<.001:continue
  rad=min(24.,.465*min(np.linalg.norm(u),np.linalg.norm(w))/math.tan(t))
  out.append([i+1,*b,round(rad,6)])
 return out+[[len(pts)-1,*v[-1],0]]
def write():
 net=[['Wire ID','From Ref','From Pin','To Ref','To Pin','Diameter','Color']]
 geo=[['Frame','ID','Index','X','Y','Z','Radius','Label']]
 for i,((n,r,p),k) in enumerate(zip(plate,ids)):
  net.append([k,*data[i][:4],round(r*2,3),data[i][4]])
  geo.extend([['Plate',k,*e,data[i][5]] for e in controls(p)])
  if i>=4:
   j=indices.index(i)
   for l,uv in enumerate(pack[:,j]):geo.append(['Sleeve',k,l,*uv.round(5),0,0,codes[j]])
   geo.extend([['Bay',k,*e,codes[j]] for e in controls(tails[j][2])])
 for f,v in [('29A Bed circuits.csv',net),('29B Bed paths.csv',geo)]:
  with open(f,'w',newline='') as g:csv.writer(g).writerows(v)
def frames(rot,off,h):
 p=build.lead(rot,off,h)
 tang=np.diff(p,axis=0);tang/=np.linalg.norm(tang,axis=1)[:,None]
 u=np.array([rot[:,1]]+[unit(a+b) for a,b in zip(tang,tang[1:])]+[np.array([0.,0.,-1.])])
 m=[rot[:,0]]
 for a,b in zip(u,u[1:]):
  m.append(unit(m[-1]-(a+b)*(m[-1]@b)/(1.+a@b)))
 xx=np.array(m);yy=np.cross(u,xx)
 length=np.r_[0.,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]
 s=length/length[-1];s=s*s*(3-2*s)
 phi=np.arctan2(yy[-1,0],xx[-1,0])*s
 ex=xx*np.cos(phi[:,None])+yy*np.sin(phi[:,None]);ey=np.cross(u,ex)
 pcs=pack[np.minimum(9,(s*10).astype(int))]
 uv=pcs+(pack[np.minimum(10,(s*10).astype(int)+1)]-pcs)*(s*10%1)[:,None,None]
 uv[-1]=pack[-1]
 wires=p[:,None,:]+ex[:,None,:]*uv[:,:,0,None]+ey[:,None,:]*uv[:,:,1,None]
 return p,wires,length[-1]
def sample(p,step=.38):
 d=np.r_[0,np.linalg.norm(np.diff(p,axis=0),axis=1).cumsum()]
 s=np.linspace(0,d[-1],int(d[-1]/step)+1)
 return CubicSpline(d,p)(s)
def bendSamples(p,r):
 return np.vstack([np.array([e.positionAt(t).toTuple()for t in np.linspace(0,1,math.ceil(e.Length()/.21)+1)])[:-1] for e in base.bends(p,r)]+[np.array(p)[-1:]])
pack=np.load('pack.npy')
if __name__=='__main__':
 write()
 print('Geometry',len(plate),len(tails))
 for m in [plate,tails]:
  w=[bendSamples(p,r) for n,r,p in m]
  for i,j in combinations(range(len(w)),2):
   d=cKDTree(w[i]).query(w[j])[0]
   g=d.min()-m[i][1]-m[j][1]
   if g<.09:print('near',m[i][0],m[j][0],round(g,3),w[j][d.argmin()])
 for a,d,l in [(0,0,0),(15,330,0),(30,0,-90),(30,180,-90)]:
  R,O,H=base.placed(a,d,l)
  pp,ws,L=frames(R,O,H)
  ww=[sample(v)for v in ws.transpose(1,0,2)]
  print(a,d,'span',L,'wire gap',min(cKDTree(ww[i]).query(ww[j])[0].min()-rads[i]-rads[j]for i,j in combinations(range(5),2)),'max',max(cKDTree(sample(pp,.1)).query(w)[0].max()+r for r,w in zip(rads,ww)))
  for j,i in enumerate(indices):
   assert np.linalg.norm(ws[0,j]-R@np.array(plate[i][2][-1])-O-R[:,1]*14)<1e-7
   assert np.linalg.norm(ws[-1,j]-np.array(tails[j][2][0])-[0,0,7.2])<1e-7
