import numpy as np
from scipy.ndimage import gaussian_filter, map_coordinates
from pathlib import Path
import subprocess,sys,os,trimesh as tm
def field(tag,k):
 out=Path(tag+str(k)+'_mat.npy')
 if out.exists():return np.load(out)
 g=tm.load(tag.split('_')[0]+str(k)+'.stl')
 origin=np.array([-127.,-38.,-31.]) if tag[0] in "GHIJKLMPQ" else np.array([-127.,-33.,-31.])
 shift=np.array([170,[86,157,232][k]])-g.bounds.mean(axis=0)[:2]
 nx=890;ny=320 if origin[1]==-38 else 280
 fn='slice'+tag+'/plate_1.gcode'
 tmp=str(out)+'.raw'
 subprocess.run(['./raster',fn,tmp,str(nx),str(ny),*map(str,origin[:2]+shift),str(101+k)],check=True)
 grid=np.memmap(tmp,dtype=np.float32,mode='r',shape=(225,ny,nx))
 # effective track-width smoothing, integrate density and convert from flow scale
 w=gaussian_filter(grid,(.60,.91,.91),mode='nearest')
 os.unlink(tmp)
 print(tag,k,'material volume',grid.sum()*.008,'high quantile',np.percentile(w[w>.9],80) if w.max()>.9 else None,flush=True)
 d=np.rint(np.clip(w/.94,0,1)*255).astype(np.uint8)
 np.save(out,d)
 return d
def density(tag,k,centers):
 d=field(tag,k)
 return map_coordinates(d,((centers-[-127,-33,-31])*5-.5).T[::-1],order=1,mode='nearest',output=np.float32)/255.
if __name__=='__main__':
 for tag in sys.argv[1:]:
  for k in [0,2]:field(tag,k)
