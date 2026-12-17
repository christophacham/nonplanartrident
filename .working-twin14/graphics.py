from picture import *
def labelwire():
 seq=cq.importers.importStep(str(out/'Clips/37 Internal servo lead and 2020 clips.step')).val().Solids()
 return {('Cable '+str(j),'10dbbd' if g.BoundingBox().zlen>220 else 'ed2131'):R.normals(mesh(g)) for j,g in enumerate(seq)}
def case(active=13):return {k:m.copy().apply_transform(mm(k[0],active)) for k,m in dock.items()}
def profile(u=13):
 g=case(u)
 for (tag,col),m in ms.items():
  if tag=='Post' or tag=='Idler':g[tag,col]=m
 g.update(labelwire())
 return g
def explode(mode):
 g={}
 for (idx,c),m in case().items():
  j=int(idx);v=(0,0,0)
  if mode=='frame':
   if j in [19,20]:v=(-11,0,0)
   elif j in [2,3]:v=(27,0,0)
  elif mode=='hardware':
   if j in [8,9]:v=(0,0,19)
   elif j in [25,26]:v=(0,0,-8)
   elif j in [4,5]:v=(0,-20,0)
   elif j in [21,22]:v=(0,-13,0)
   elif j in [23,24]:v=(0,-4,0)
   elif j in [19,20]:v=(-8,0,0)
   elif j in [2,3]:v=(16,0,0)
  elif mode=='mount':
   if j in [23,24]:v=(0,-6,0)
   if j in [25,26]:v=(0,0,-8)
   if j in [19,20]:v=(-12,0,0)
   if j in [2,3]:v=(15,0,0)
   if j not in [0,2,3,19,20,23,24,25,26]:continue
  elif mode=='guide':
   if j in [8,9]:v=(0,0,17)
   if j in [25,26]:v=(0,0,-10)
   if j not in [8,9,13,14,15,16,17,18,25,26]:continue
  g[idx,c]=m.copy().apply_translation(v)
 return g
def export():
 g={}
 for (tag,c),m in ms.items():
  if tag=='Hose':continue
  if tag in ('Lever','Caddy','Head'):m=m.copy().apply_translation(S.origin)
  g[tag,c]=m
 R.A.clear();R.hose(S.origin)
 for key,ls in R.A.items():g[key]=R.normals(tm.util.concatenate(ls))
 g.update(case());g.update(labelwire())
 model=tm.Scene();names=pose(13)
 for (tag,c),m in g.items():
  v=m.copy().apply_transform(tm.transformations.rotation_matrix(-pi/2,X)@np.diag([.001,.001,.001,1])@T([195,-195,300]))
  v.visual=tm.visual.TextureVisuals(material=tm.visual.material.PBRMaterial(name=c,baseColorFactor=list(bytes.fromhex(c))+[255],metallicFactor=.22 if c in [brass,steel] else .05,roughnessFactor=.55,doubleSided=True))
  n=names[int(tag)][0] if tag.isdigit() else tag+' '+c
  model.add_geometry(v,geom_name=n,node_name=n)
 f=out/'Trident - shoulder screws and internal clips.glb';model.export(f);print(len(tm.load_scene(f).geometry),f.stat().st_size)
if __name__=='__main__':
 see(profile(),'station',[.82,-1,.51],[-360,7,-94.2],94,(808,900))
 see(explode('mount'),'mount',[.64,-1,.30],[-369,2,-92],99,(820,924))
 see(explode('guide'),'guide',[.93,-1,.45],[-347,12,-89],85,(668,892))
 see(explode('hardware'),'explode',[.65,-1,.43],[-368,2,-90],108,(908,1032))
 see(profile(0),'dropped',[.66,-1,.39],[-362,5,-93],98,(830,950))
 export()
