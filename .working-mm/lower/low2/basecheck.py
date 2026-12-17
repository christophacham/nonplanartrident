from base import *
import json,gzip,base64,pickle,fcl
R2=Path('../../../outputs/R2 250')
exec('def scene():'+Path('../../../.working-bed-wire/check.py').read_text().split('def scene():')[1].split('def objects')[0].replace('ROOT/', 'R2/'))
exec('def wrap('+Path('../../../.working-bed-wire/check.py').read_text().split('def wrap(')[1].split('def scene')[0])
def trsf(g,r,o):g.setTransform(fcl.Transform(np.ascontiguousarray(r),np.array(o)))
def pieces():
 from collections import defaultdict
 h=defaultdict(list)
 for n,c,v,t in scene():
  if n=='plate':continue
  if n=='gantry' and v[:,1].min()>160 and v[:,1].max()<235:n='beam'
  h[n].append(tm.Trimesh(v,t,process=False))
 return h
if __name__=='__main__':
 a=pieces()
 for k in ['gantry','beam','head','rear']:
  for i,m in enumerate(a[k]):
   if k=='head' and m.bounds[0,2]>-186:continue
   print(k,i,np.round(m.bounds.ravel(),1),len(m.faces))
