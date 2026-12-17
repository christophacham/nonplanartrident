from design import *
dest=root/'outputs'/'DownDraft19'
dest.mkdir(exist_ok=True)
ringfile='05 DD19 - Installed clearance rings'
def ringname(k):return 'Guide - '+names[k]+' - %.2f deg'%angles[k]
@lru_cache(None)
def ring(k):
 f='guide19'+k+'.brep'
 if Path(f).exists():return rd(f[:-5])
 # Preserve the reference wire centerlines and connect all six ribs at the torus
 obj=vert(k).Solids()
 a=obj[0].fuse(*obj[1:],tol=1e-6).clean()
 assert len(a.Solids())==1 and a.isValid(), (k,len(a.Solids()))
 a=a.Solids()[0]
 a.exportBrep(f)
 return a
def rings():
 a=cq.Assembly(name=ringfile)
 for k in codes:
  p=ring(k)
  v=(X[k]+xref[k],0,zref[k])
  a.add(p,name=ringname(k),loc=cq.Location(cq.Vector(*v)),color=co('1AB5A1'))
  print(k,v,(38-.75)*np.tan(np.deg2rad(angles[k]))+zref[k],p.Volume(),p.isValid(),flush=True)
 return a
if __name__=='__main__':
 a=rings()
 f=dest/(ringfile+'.step');a.export(str(f))
 q=cq.importers.importStep(str(f)).val()
 print('guides',len(q.Solids()),q.isValid())
 for k,g in zip(codes,sorted(q.Solids(),key=lambda n:box(n)[0])):
  b=box(g);print(k,b)
  assert abs(b[:2].mean()-X[k]-xref[k])<.001 and abs(b[2:4].mean())<.001
  assert abs(b[5]-.29-zref[k]-37.25*np.tan(np.radians(angles[k])))<.002
 assert len(q.Solids())==4 and q.isValid()
