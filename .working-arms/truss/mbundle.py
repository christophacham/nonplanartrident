import gzip, json,base64,numpy as np
from pathlib import Path
collection={}
def enc(data):return base64.b64encode(data).decode()
def pack(name):
 b=Path(name+'.stl').read_bytes()
 assert int.from_bytes(b[80:84],'little')*50+84==len(b)
 a=np.ndarray(shape=((len(b)-84)//50,9),dtype='<f4',strides=(50,4),offset=96,buffer=b)
 # triangle positions at ten micron resolution for the visual model
 collection[name]=enc(np.rint(a*100).astype('<i2').tobytes())
for k in [0,2]:
 for mode in ['M','long','cross','web']:pack(mode+str(k))
 for i in [1,2,3,4,5,7,9,11,13,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30]:
  pack(f'obj{k}_{i}')

for j in [1,2,3]:pack(f'track{j}')
for k in [0,1,2]:
 grid=np.load('M_pkg'+str(k)+'_mat.npy',mmap_mode='r')
 mask=np.packbits(grid[:223 if k==2 else 215,::-1,:]>66,bitorder='little')
 collection['mask'+str(k)]=enc(mask.tobytes())
b=enc(gzip.compress(json.dumps(collection,separators=(',',':')).encode(),compresslevel=7))
out=Path('mshell.html').read_text().replace('VENDOR_LICENSE',Path('node_modules/three/LICENSE').read_text()).replace('CAD_PAYLOAD',b).replace('VIEWER_JS',Path('mcode.js').read_text().replace('</script>','<\\/script>')).replace('FALLBACK_PNG',enc(Path('kitM/Front.png').read_bytes()))
Path('kitM/Inspect arms.html').write_text(out)
print(len(out))
