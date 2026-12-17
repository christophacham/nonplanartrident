from quick import *
from full import *
from scene import nearest
from assemble import selected
create()
o=R['A02']
q=o['path'].copy()
pins=tr.collision.CollisionManager()
a=next(r for r in json.load(open('kit/Source/Controls.json'))['ties'] if r['i']==495)
pins.add_object("tie",fast(drawn(a['i'],a['h'])))
for rm in [0,1]:
 for rad in [2.6,3,4,4.6,5,5.5,6]:
  # interior radius at vertex 3
  v=np.delete(q,4,0)if rm else q
  e,m,ra=rounded(v,o['bend'])
  rads=[]
  for i,(x,y,z)in enumerate(zip(v,v[1:],v[2:])):
   ang=np.arccos(unit(x-y)@unit(z-y))
   rads.append(min(o['bend'],min(np.linalg.norm(x-y)*(.97 if i==0 else .43),np.linalg.norm(y-z)*(.97 if i+3==len(v)else .43))*math.tan(ang*.5)))
  rads[2]=rad
  end=vec(v)
  a1,b1,c1=v[2:5];u=unit(a1-b1);w=unit(c1-b1);angle=np.arccos(u@w);center=b1+unit(u+w)*rad/np.sin(angle*.5);d0=rad/np.tan(angle*.5);p0=b1+u*d0
  selectedpts=np.array([center+(p0-center)*np.cos(t)-rad*u*np.sin(t)for t in np.linspace(0,math.pi-angle,61)])
  gmin=min([nearest(p)[0]-1.175 for p in selectedpts])
  dist=min([cKDTree(detailed(o2,.2)).query(selectedpts)[0].min()-1.175-o2['diameter']/2 for k,o2 in R.items()if k!='A02'])
  print(rm,rad,round(d0,2),round(gmin,3),round(dist,3))
