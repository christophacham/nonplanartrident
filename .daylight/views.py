from test import *
import ray,trimesh as tm
from PIL import Image,ImageDraw
from ray import font
out=Path('../outputs/R2 250/Daylight')
exec(Path('illum/draw.py').read_text().split('def mesh')[1].split('def setupCAD')[0].join(['def mesh','']))
ray.D['kit']=mesh([(v,f,c)for k,v,f,c in refs if (k,v.shape) and not str(k).startswith('73')])
ray.D['head']=mesh([(v,f,'ce2429' if k=='78-0' else '3e464e')for k,v,f in heads['4010']])
for k in ['head','kit']:ray.static[k]=tri(*ray.D[k])
ray.init(np.array([125,125]))
ray.scene.pop('moving')
gold='ffb716';cyan='06cec4';pink='e94c78'
def view(group,cam,name):
 rows=[]
 for k,l,color in group:
  c,a,n,t=st[k];T=np.eye(4);T[:3,:3]=np.stack([a,np.cross(n,a),n],1);T[:3,3]=c
  for x,z,dim,col in [(0,0,[l,11,5],color)]+[(x,3,[3,3.5,1.2],'ffffe9')for x,y in pcb[str(l)]['LED']]:
   m=tm.creation.box(dim);m.apply_translation([x,0,z]);m.apply_transform(T);rows.append((m.vertices,m.faces,col))
 ray.D['lamps']=mesh(rows);ray.scene['lamps']=tri(*ray.D['lamps'])
 pic=ray.render(cam,1440,1200);pic.save(w/(name+'.png'))
 print(name,flush=True)
g=[('Wing-414-54',270,gold),('Spool side',270,gold),('Visor',270,cyan)]
cam=([-905,-940,565],[-195,178,-150],32)
view(g,cam,'primary')
view(g,([300,-660,-287],[-195,155,-105],42),'under')
view([('Bridge',370,gold),('L window',270,cyan),('R window',270,cyan),('L tail',158,pink),('R tail',158,pink),('Deck',270,gold)],([-1050,-1070,520],[-195,160,-200],33),'other')
