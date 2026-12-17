from pathlib import Path
import re,numpy as np,sys
for fn in sys.argv[1:]:
 print(fn)
 x=Path(fn).read_bytes().replace(b'\r',b'')
 keep=re.compile(rb'^#([0-9]+)=(?:NEXT_ASSEMBLY_USAGE_OCCURRENCE|PRODUCT_DEFINITION_SHAPE|CONTEXT_DEPENDENT_SHAPE_REPRESENTATION|ITEM_DEFINED_TRANSFORMATION|\(\s*REPRESENTATION_RELATIONSHIP|AXIS2_PLACEMENT_3D)',re.M)
 dd={int(y[1]):x[y.start():x.index(b';',y.start())]for y in keep.finditer(x)}
 def refs(k):return [int(a)for a in re.findall(rb'#(\d+)',dd[k].split(b'=',1)[1])]
 def nodes(ty):return [k for k,obj in dd.items()if obj.split(b'=',1)[1].startswith(ty.encode())]
 instances=nodes('NEXT_ASSEMBLY_USAGE_OCCURRENCE');pds={refs(n)[-1]:n for n in nodes('PRODUCT_DEFINITION_SHAPE')};ctx={refs(n)[-1]:n for n in nodes('CONTEXT_DEPENDENT_SHAPE_REPRESENTATION')};edges={n:refs(n)[-2:]for n in instances}
 axes={p for n in nodes('ITEM_DEFINED_TRANSFORMATION')for p in refs(n)}
 ids={a for p in axes for a in refs(p)}
 for m in re.finditer(rb'^#(\d+)=(?:CARTESIAN_POINT|DIRECTION)\(',x,re.M):
  if int(m[1])in ids:dd[int(m[1])]=x[m.start():x.index(b';',m.start())].replace(b'\n',b'')
 def line(k):return dd[k]
 exec(open('../../../.work-bed-select/inspect_step.py').read().split('from pars import *')[1].split('def walk')[0])
 def walk(n,M=np.eye(4),path=()):
  W=M@matrix(n)
  if re.search('ge5c|mic6|knurl|250mm Bed|bed spacer|bed.frame',part(n),re.I):print(part(n),W[:3,3].round(3))
  for j,(u,v)in edges.items():
   if u==edges[n][1]:walk(j,W,path+(n,))
 for a,(u,v)in edges.items():
  if u not in set(v1 for u1,v1 in edges.values()):walk(a)
