from view import *
def review():
 sc=tm.Scene()
 objs=combine(scope='all',shift=[0,0,0])
 # Remove only nominal flat rear sheet faces, preserve panel fasteners and insert the grommet cut in this mockup only.
 for key,m in list(objs.items()):
  if key==('Frame','232c35'):
   xyz=m.vertices
   mask=((xyz>=[-386.53,402.98,-506.53])&(xyz<=[-3.49,406.02,-33.48])).all(axis=1)
   panel=mask[m.faces].all(1)
   print('sheet',panel.sum())
   nm=m.copy();nm.update_faces(~panel);nm.remove_unreferenced_vertices();objs[key]=nm
 objs['Grommet position','2a3744']=normal(mesh(box((-386.5,403,-506.5),(-3.5,406,-33.5)).cut(cyl((-354,401,-48),Y,4,8))))
 print('export',len(objs))
 for (tag,c),m in objs.items():
  if not len(m.faces):continue
  v=m.copy().apply_transform(tm.transformations.rotation_matrix(-pi/2,X)@np.diag([.001,.001,.001,1])@T([195,-195,300]))
  v.visual=tm.visual.TextureVisuals(material=tm.visual.material.PBRMaterial(name=c,baseColorFactor=list(bytes.fromhex(c))+[255],metallicFactor=.20 if c==steel else .05,roughnessFactor=.58,doubleSided=True))
  n=(('V14 - '+parts[int(tag)][0]) if tag.isdigit() else tag+' '+c)
  sc.add_geometry(v,node_name=n,geom_name=n)
 f=dest/'Trident with V14 wiring.glb';sc.export(f);print(len(tm.load_scene(f).geometry),f.stat().st_size,flush=True)
def boards():
 # Render from the actual parked solids and the cable model.
 see('front',combine(scope='plug'),[.90,-1,.27],[-361,10,-88],105,(955,1140),2)
 see('lead',combine(scope='rail'),[1.25,.52,-.83],[-385,33,-47],64,(1060,604),2)
 see('exit',combine(scope='rear'),[-.34,1,.50],[-357,402,-59],70,(1060,604),2)
 see('top',combine(scope='run',mode='cut'),[1,-.38,-.55],[-383,190,-46],149,(1880,626),2)
 see('back',combine(scope='rear'),[.21,1,.13],[-347,405,-284],539,(440,1384),2)
 see('key',combine(scope='naked',mode='explode'),[1.24,-1,.46],[-352,8,-90],98,(1000,866),2)
 see('press',combine(lift=0,scope='naked'),[1.24,-1,.46],[-352,8,-90],98,(1000,866),2)
 see('center',combine(scope='all',shift=[0,0,0]),[.48,-1,.38],[-192,170,-307],794,(932,1144),2)
if __name__=='__main__':review();boards()
