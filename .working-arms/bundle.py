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
 for mode in ['y','x','c','a','o','cross']:pack(mode+str(k))
 for i in [1,2,3,4,5,7,9,11,13,15,17,18,19,20,21,22,23,24,25,26,27,28,29,30]:
  pack(f'obj{k}_{i}')
  if i<=7:pack(f'old{k}_{i}')
for j in [1,2,3]:pack(f'half{j}')
b=enc(gzip.compress(json.dumps(collection,separators=(',',':')).encode(),compresslevel=7))
out=Path('shell.html').read_text().replace('VENDOR_LICENSE',Path('node_modules/three/LICENSE').read_text()).replace('CAD_PAYLOAD',b).replace('VIEWER_JS',Path('code.js').read_text().replace('</script>','<\\/script>')).replace('FALLBACK_PNG',enc(Path('iso0.png').read_bytes()))
Path('kit/Compare arms.html').write_text(out)
print(len(out))
