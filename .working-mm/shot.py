import numpy as np,sys
from basecheck import *
import zipfile
z=zipfile.ZipFile(Path.home()/'Downloads'/'R2-Mellow-keyed-20-final.zip')
from PIL import Image
from scipy.ndimage import gaussian_filter,maximum_filter,minimum_filter
from numba import njit
src=Path('../.working-bay-review/rend5.py').read_text()
exec(src[src.index('@njit'):src.index('draws,paths=')].replace('@njit(cache=True)','@njit'))
xf,t,h=reference(2)
draws=[]
for e in z.namelist():
 n=e.split(' - ',1)[-1][:-4]
 if 'Mellow' in n:c='232e35' if 'Keyed' in n else 'ce3025' if 'Twin signal' in n else 'e6b45e' if 'Bushing' in n or 'Insert' in n else 'efeddf' if 'XH-' in n or 'MZ1' in n else '242328' if 'MZ2' in n or 'NC switch' in n or 'strap' in n or 'screw' in n else '9badbc' if 'Guide' in n else 'c0cbd0'
 elif 'pring steel' in n:c='8599ab'
 elif 'Plate - ' in n:c='4a525d'
 elif '413' in n or '221-412' in n or 'Lever' in n:c='ef871f' if 'Lever' in n else '8798a3' if 'WAGO' in n else '343a42'
 elif 'Bed wire' in n:c='3d983b' if 'BS0' in n or 'PE' in n else '3f4e5b'
 elif 'T frame' in n:c='383f46'
 elif 'over' in n:c='273338'
 else: c='3f4b58'
 b=z.read(e);v=np.frombuffer(b,dtype='3f,(3,3)f,u2',offset=84)['f1'].reshape(-1,3)
 v=(v-t)@xf
 if (v.max(0)<[-294,173,-354]).any()or(v.min(0)>[-112,369,-237]).any():continue
 v=v*[1,-1,-1];faces=np.arange(len(v),dtype=np.int32).reshape(-1,3)
 draws.append((n,'part',c,v,faces))
s=src[src.index('def view'):src.index('if __name__')].replace("a.save(key+'.webp',quality=88,method=5)","a.save(key+'.png')").replace("key+'.webp'","key+'.png'")
exec(s)
view('Installed',1390,890,[-176,-293,289],135,(1.02,-1.32),10)
for i in range(len(draws)):
 n,grp,c,v,f=draws[i];draws[i]=n,grp,c,v*[1,-1,-1],f
view('Leads',1320,862,[-211,254,-310],156,(.25,.31),10)
src0=draws.copy()
def staged(name,origin,axis,span):
 eye=np.array(axis);eye=eye/np.linalg.norm(eye);right=np.cross(-eye,[0,0,1.]);right/=np.linalg.norm(right);down=np.cross(right,eye)
 trans=np.stack([right,down,-eye]).T
 draws[:]=[(n,g,c,(v-origin)@trans,f)for n,g,c,v,f in src0 if 'Mellow -' in n or 'Bed wire -' in n or 'Plate -' in n or 'T frame -' in n or '413 -' in n]
 view(name,1320,792,[0.,0.,0.],span,(0,0),10)
staged('Probe',[-173,292,-288],[1.,1.27,.60],108)
staged('Signal',[-211,252,-306],[.63,1.16,-2.9],161)
