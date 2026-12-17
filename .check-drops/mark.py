from calcs import *
import shapely as s
def piece(i,c='shell'):
 b=(next((src.parent/'Heat-set deck').glob(f'0{i} *.stl'))if i in [1,4] else Path('../.working-np-inlay/'+c+str(i)+'.stl'))
 o=tr.load(b)
 o.apply_translation([195,195,500]);o.apply_transform(np.diag([-1.,1.,-1.,1.]))
 return o
def section(o,z,tol=.08):
 arr=[]
 for p in o.section([0,0,1],[0,0,z]).discrete:
  g=s.Polygon(p[:,:2]).buffer(0).simplify(tol)
  if g.area<.1:continue
  for a in s.get_parts(g):
   arr.append(np.round(np.array(a.exterior.coords)[:-1],2).tolist())
 return arr
if __name__=='__main__':
 data={}
 for i in range(1,5):
  o=piece(i)
  print(i,o.bounds)
  data[str(i)]=section(o,-501.25)
  if i in (2,3):data['i'+str(i)]=section(piece(i,'color'),-500.3,.07)
  print(len(data[str(i)]),max(map(len,data[str(i)])))
 data['routes']={}
 for k in ['LP','RP','M0A1','M1A1','EV1','EC1','K02']:
  data['routes'][k]=np.array(s.LineString(crossing(k,-500)[:,:2]).simplify(.4).coords).round(2).tolist()
 json.dump(data,open('top.json','w'))
