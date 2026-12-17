import json,struct,numpy as np
from pathlib import Path
def scene(path):
 with open(path,'rb') as f:
  id,v,n,jlen,jkey=struct.unpack('<4sIIII',f.read(20))
  assert id==b'glTF'
  return json.loads(f.read(jlen)),jlen+28
a,base=scene('printer.glb')
if __name__=='__main__':
 print(len(a['nodes']),len(a['meshes']),a['scenes'][0]['nodes'][:3],a['asset'])
 for i,n in enumerate(a['nodes']):
  lab=n.get('name','')
  if i<3 or any(s in lab.lower() for s in ['guide rod','radial holder','cpap','magnetic lift','spring steel','nozzle','integrated','12032','blow','arm ','honeycomb','y motor','z block']) or i in a['scenes'][0]['nodes'][:15]:print(i,lab,n.get('mesh'),len(n.get('children',[])),str(n.get('matrix',''))[:110])
 print(str(a['nodes'][0])[:330],str(a['meshes'][0])[:340],a['accessors'][0],a['bufferViews'][0])
