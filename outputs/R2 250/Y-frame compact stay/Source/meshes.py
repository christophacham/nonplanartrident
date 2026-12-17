from space import *
import gzip
from route import active,routes
def stubframe():
 # Keep the existing 300 mm guides and motor bodies. Represent fine threads as major-diameter cylinders.
 items=jsonread('frame.mesh')
 for i,(_,x,y) in enumerate([(0,-199.2,358),(1,-358,36),(2,-32,36)]):
  sel=[3,6,7][i]
  items[sel]=pack([('T8 screw','aebacd','fixed','rails',cq.Solid.makeCylinder(4,333,(x,y,-553)))])[0]
 return items
all=[]
all+=pack(groups('lift'))
for k in ['housing','deck','bay']:
 for j,v in enumerate(jsonread(k+'.mesh')):
  if k=='lift' and j==148:v[1]='345267'
  all.append(v)
all+=stubframe()+pack(extras())
all+=pack([(n,c,m,'probe' if n.startswith('MZ') else 'local' if m=='bed' else 'active',g)for n,g,c,m in active()])
print(len(all),flush=True)
for lay in set(i[3]for i in all):
 print(lay,sum(len(i[4])+len(i[5])for i in all if i[3]==lay))
r2={'items':all,'fixed':routes()[1],'tags':routes()[2]}
Path('b64').write_text(base64.b64encode(gzip.compress(json.dumps(r2,separators=(',',':')).encode(),compresslevel=4)).decode())
