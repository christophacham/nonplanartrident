from space import *
from collections import Counter
from scipy.spatial.transform import Rotation
def routes():
 bed=table(r/'Bed electrical/29B Bed paths.csv')
 bay=table(r/'Full Onshape wiring/68 R2 channels.csv')
 codes={x['Wire ID']:x for x in table(r/'Full Onshape wiring/67 R2 from-to.csv')}
 lines={}; fixed={}; tags=[]
 for i in table(r/'Bed electrical/29A Bed circuits.csv'):
  k=i['Wire ID']
  if k.startswith('BH'):continue
  def pts(t):return [[float(u[q]) for q in 'XYZ']for u in bed if u['ID']==k and u['Frame']==t]
  lines[k]=dict(color=i['Color'],r=float(i['Diameter'])/2,a=pts('Plate'),b=pts('Bay'),uv=pts('Sleeve'))
 for k,c in codes.items():
  rows=[x for x in bay if x['ID']==k and x['Class'] not in ['Plug','Mock']]
  if not rows:continue
  ps=[[float(row[q])for q in 'XYZ']for row in rows]
  fixed[k]=dict(color=c['Color'],r=float(c['Diameter'])/2,p=ps,group=rows[0]['Class'])
 for row in bay:
  if row['Class']in ['Plug','Mock']: tags.append([row['ID'],row['Class'],*[float(row[q])for q in ['X','Y','Z','Radius','Y2','Z2']]])
 return lines,fixed,tags
def install(g,m):
 rot,o=m
 vec=Rotation.from_matrix(rot).as_rotvec(degrees=True)
 if np.linalg.norm(vec)>1e-6:g=g.rotate((0,0,0),tuple(vec),np.linalg.norm(vec))
 return g.translate(tuple(o))
def tube(p,r0):
 p=np.array(p);p=p[np.r_[True,np.linalg.norm(np.diff(p,axis=0),axis=1)>.001]]
 ed=cq.Edge.makeSpline([cq.Vector(*v) for v in p])
 sec=cq.Wire.makeCircle(r0,ed.startPoint(),ed.tangentAt(0))
 return cq.Solid.sweep(sec,[],cq.Wire.assembleEdges([ed]),True,False)
def small(p,rad):
 # use the project's circular bend convention
 ns=dict(cq=cq,np=np,math=math)
 code=(r/'T-frame/Source/base.py').read_text()
 exec('def bends('+code.split('def bends(')[1].split('def tube(')[0],ns)
 try:
  ed=ns['bends'](p,rad);sec=cq.Wire.makeCircle(rad,ed[0].startPoint(),ed[0].tangentAt(0));g=cq.Solid.sweep(sec,[],cq.Wire.assembleEdges(ed),True,False,transitionMode='transformed')
  if g.isValid() and len(g.Solids())==1:return g
 except Exception:pass
 return tube(p,rad)
def active():
 lines,fix,tags=routes()
 for k,v in lines.items():
  yield k+' moving',small(v['a'],v['r']),v['color'][1:],'bed'
  yield k+' tail',small(v['b'],v['r']),v['color'][1:],'fixed'
 for k in ['A32','A33','A34','B01','B02']:
  v=fix[k];yield k+' bay',small(v['p'],v['r']),v['color'][1:],'fixed'
 for i in [29,76]:yield ('MZ1' if i==29 else 'MZ2')+' old route',extra(i),'b481ed','bed'
if __name__=='__main__':
 lines,fixed,tags=routes()
 print(len(lines),len(fixed),len(tags),Counter(v['group'] for v in fixed.values()),flush=True)
 Path('routes.json').write_text(json.dumps([lines,fixed,tags]))
 for n,g,c,m in active():
  print(n,g.isValid(),len(g.Solids()),round(g.Volume(),2),flush=True);g.exportBrep('mesh/'+n.split(' ')[0]+n.split(' ')[1]+'.brep')
 for args in [(20,5,0),(0,0,0),(30,90,0)]:
  s=sleeve(pos(*args));print(args,ds(s),s[0],s[-1],flush=True)
  g=tube(s,4.25);print('sleeve',g.isValid(),g.Volume(),flush=True)
