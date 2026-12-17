from snap import *
from OCP.Interface import Interface_Static
from trimesh import Trimesh
save=out/'CAD'/'5H Y-frame - wired 20 deg.step'
def comp():
 body=collect()
 lines,fix,tags=routes()
 for k,v in fix.items():
  if k in ['A32','A33','A34','B01','B02'] or max(q[2] for q in v['p'])>-445:continue
  try:
   g=small(v['p'],v['r'])
   if not g.isValid() or len(g.Solids())!=1 or g.Volume()<1:raise ValueError('bad solid')
   body.append(('65 '+k,g,v['color'][1:],'routes'))
  except Exception as e:print('skipped',k,e,flush=True)
 for n,kind,*q in tags:
  if max(q[2],q[-1])>-445:continue
  a=np.minimum(q[:3],q[3:]);sz=np.abs(np.array(q[:3])-q[3:])
  if min(sz)<.05:continue
  body.append((kind+' '+n,cq.Solid.makeBox(*sz,tuple(a)),'ce8f45' if kind=='Mock' else 'b7bbbc','marker'))
 return body
if __name__=='__main__':
 body=comp()
 a=cq.Assembly(name='5H Y-frame wired - 20 deg at 5 deg')
 for i,(n,g,c,l)in enumerate(body):
  if not g.isValid():print('bad',i,n);continue
  a.add(g,name=f'{i+1:03d} {n}',color=cq.Color(*(v/255 for v in bytes.fromhex(c))))
 print('parts',len(body),flush=True)
 a.export(str(save),write_pcurves=True)
 print('export',save.stat().st_size,flush=True)
 b=cq.importers.importStep(str(save)).val().Solids();print('solids',len(b),flush=True);print('invalid',[(i,body[i][0])for i,g in enumerate(b)if not g.isValid()],flush=True)
