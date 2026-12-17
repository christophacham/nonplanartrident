from pathlib import Path
import trimesh as tr,sys,numpy as np,zipfile,json
side=sys.argv[1]
folder=Path('slice'+side)
folder.mkdir(exist_ok=True)
name='Trident R2 - radial arms '+side
t=[]
for k,desc in enumerate(['Front left','Front right','Rear']):
 m=tr.load(side+str(k)+'.stl')
 assert m.is_volume
 if side in ['s','t']:m.apply_transform(tr.transformations.rotation_matrix(np.pi/2*(1 if k==1 else -1),[1,0,0]))
 t.append((m,desc+' - R2 radial arm',170,[86,157,232][k]))
src=Path('../.working-fascia/build/flushprint.py').read_text()
src=src[src.index('with zipfile.ZipFile'):].replace('rimpack/','../.working-fascia/build/rimpack/')
exec(src)
