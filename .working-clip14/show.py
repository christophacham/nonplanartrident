from review import *
def export():
 g=pickle.load(open(S.work/'scene.pkl','rb'))
 for k in list(g):
  if k[0] in ('Shoe','Shoe screws','Dock','Pad','Fixings','Hose'):del g[k]
  elif k[0] in ('Head','Lever','Caddy'):g[k].apply_translation(S.origin)
 R.A.clear();R.hose(S.origin)
 for key,ls in R.A.items():g[key]=R.normals(tm.util.concatenate(ls))
 g.update(hardware);g.update(wireParts)
 sc=tm.Scene()
 for (tag,col),m in g.items():
  v=m.copy().apply_transform(tm.transformations.rotation_matrix(-pi/2,[1,0,0])@np.diag([.001,.001,.001,1])@T([195,-195,300]))
  v.visual=tm.visual.TextureVisuals(material=tm.visual.material.PBRMaterial(name=col,baseColorFactor=list(bytes.fromhex(col))+[255],metallicFactor=.15,roughnessFactor=.56,doubleSided=True))
  n=q[int(tag[4:])][0] if tag.startswith('clip') else ('V13 dock '+tag if tag.isdigit() else tag+' '+col)
  sc.add_geometry(v,node_name=n,geom_name=n)
 f=outdir/'Trident inside routing.glb';sc.export(f);saved=tm.load_scene(f)
 print(len(saved.geometry),f.stat().st_size,[n for n in saved.geometry if 'clip' in n or 'lead' in n])
if __name__=='__main__':
 render('loose',{('clip','db252e'):normal(mesh(clip()))},[.8,1.12,1.5],[0,1,5],15.9,680,562,2)
 render('rail',cutaway(),[.56,-1,.53],[0,5.9,-4.35],20.6,680,562,2)
 render('bend',group([488,479,487,41,42]),[1,-.38,-.44],[-385,371,-68],108,680,562,2)
 render('run',group([488,480,479,487],True),[1,.17,-.62],[-380,201,-61],123,1950,520,2)
 export()
