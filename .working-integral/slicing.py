from pathlib import Path
import zipfile,sys,json,trimesh as tm,numpy as np
N=sys.argv[1];fn=sys.argv[2];mode=sys.argv[3]
folder=Path('slice'+N);folder.mkdir(exist_ok=True)
name='DownDraft CPAP '+N
t=[]
def pose(m,M):
 m=m.copy().apply_transform(M)
 m.apply_translation(-m.bounds[0])
 assert m.is_volume
 return m
def MX(a):return tm.transformations.rotation_matrix(np.deg2rad(a),[1,0,0])
def MY(a):return tm.transformations.rotation_matrix(np.deg2rad(a),[0,1,0])
def MZ(a):return tm.transformations.rotation_matrix(np.deg2rad(a),[0,0,1])
if mode.startswith('side'):
 m=tm.load(fn+'.stl')
 for j,(s,lb) in enumerate([(-1,'Left'),(1,'Right')]):
  r=m.copy().apply_scale([s,1,1])
  mat={'side':MX(-90),'side2':MY(-s*90),'side3':MX(90),'side4':MX(180)}[mode]
  q=pose(r,mat);t.append((q,lb+' - CPAP side',140+60*j,160))
elif mode=='split':
 t=[(tm.load(fn+str(i)+'.stl'),'Inlet - '+lb,104+i*130,160) for i,lb in enumerate(('front','back'))]
else:
 m=tm.load(fn+'.stl')
 mat={'cap':MX(-90),'cap2':MX(90),'cap3':MX(180),'cap4':MX(0),'cap5':MY(-90)@MZ(44),'cap6':MY(90)@MZ(44)}[mode]
 t=[(pose(m,mat),'Bridge',170,160)]
src=Path('../.working-fascia/build/flushprint.py').read_text()
src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/','../.working-fascia/build/rimpack/')
src=src.replace(" objs=''",''' d.update({'enable_support':'0','wall_loops':'4','enable_overhang_speed':'1','bridge_speed':['25'] if isinstance(d['bridge_speed'],list) else '25','brim_type':'outer_only','brim_width':'4','layer_height':'0.2'})
 print(d['printer_model'],d.get('filament_type'),d['layer_height'],d['enable_support'])
 objs=\'\' ''').replace("objs='' ;","objs='';")
for i,(g,n,x,y) in enumerate(t):g.export(folder/(n+'.stl'))
exec(src)
