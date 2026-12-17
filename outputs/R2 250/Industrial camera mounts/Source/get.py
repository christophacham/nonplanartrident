from arm import *
def make(k,rev,folder):
 p,R,a,n,o,d,s,L,u,w,A,Bs,T=basis(k)
 g=mount(k,rev)
 print(k,g.isValid(),len(g.Solids()),round(g.Volume(),1),len(g.Faces()),flush=True)
 assert g.isValid()and len(g.Solids())==1
 g.exportBrep(str(folder/(k+'.brep')))
 g.exportStep(str(folder/(k+'.step')))
 m=tm.Trimesh(*tess(g))
 M=np.stack([d,Z,s],0)
 if np.linalg.det(M)<0:M[0]*=-1
 m.vertices=(m.vertices-a)@M.T
 m.apply_translation(-m.bounds[0])
 m.export(folder/(k+'.stl'));m=tm.load(folder/(k+'.stl'))
 print(k,'mesh',m.is_volume,len(m.split()),'size',m.extents.round(3),'base',round(m.area_faces[m.triangles[:,:,2].max(1)<.0005].sum(),2),'ratio',round(m.area_faces[m.triangles[:,:,2].max(1)<.0005].sum()*m.extents[2]/m.volume,3),flush=True)
 if not m.is_volume:
  print('mesh error',m.is_watertight,m.is_winding_consistent,m.euler_number,m.body_count,len(m.faces),flush=True)
 assert m.is_volume and m.body_count==1
if __name__=='__main__':
 folder=Path('r'+sys.argv[1]);folder.mkdir(exist_ok=True)
 for k in sys.argv[2]:make(k,int(sys.argv[1]),folder)
