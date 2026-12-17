"""Export display meshes for the matched views, with actual solid half sections."""
from library import *
import base64,gzip,json
from collections import Counter
def as64(x,dtype):
    return base64.b64encode(np.asarray(x,dtype).tobytes()).decode()
def encode(obj,geo,kind,section=0):
    v,f=geo.tessellate(.018 if obj.group in ['joint','arm'] else .05,.16 if obj.group in ['joint','arm'] else .28)
    if not f:return
    p=np.array([t.toTuple() for t in v])
    return [kind,obj.name,obj.color,obj.group,obj.station,obj.movement,section,as64(np.rint(p*50),'<i2'),as64(f,'<u4')]
def process():
    common,A,B=models()
    results=[]
    for k,group in enumerate([common,A,B]):
        masks=[placed(box(-151,90,0,70,-55,35),j)for j in range(3)]
        for i,obj in enumerate(group):
            if obj.group=='loop':continue
            g=obj.geo
            if obj.group in ['arm','joint'] and obj.movement!='stud':
                results.append(encode(obj,g,k,1))
                clip=masks[obj.station]
                a=g.intersect(clip)
                if len(a.Solids()):results.append(encode(obj,a,k,2))
            else:results.append(encode(obj,g,k))
    data=base64.b64encode(gzip.compress(json.dumps(results,separators=(',',':')).encode(),6)).decode()
    (cache/'parts.txt').write_text(data)
    print('Saved',len(results),'meshes',len(data),'bytes')
if __name__=='__main__':process()
