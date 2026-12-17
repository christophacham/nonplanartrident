from gl import *
import gzip,base64
data=json.loads(gzip.decompress(base64.b64decode(open("archive","rb").read())))
def en(x):return base64.b64encode(x.tobytes()).decode()
for i in [72,50]:
 g=next(v for v in mesh(i).split(only_watertight=False) if v.bounds[0,1]<-8 and v.bounds[0,2]<-580 and 40< v.extents[0]<51)
 for j in [0,1]:
  a=g.vertices.copy();b=g.faces.copy()
  if j:a[:,0]=-390-a[:,0];b=b[:,::-1]
  data.append(['Corner visual reference',en((a+np.array([195.,-140.0820323027551,311])).astype('f')),en(b.astype('uint32')),'32465a','feet',i])
open('archive2','wb').write(base64.b64encode(gzip.compress(json.dumps(data,separators=(',',':')).encode(),compresslevel=3)))
