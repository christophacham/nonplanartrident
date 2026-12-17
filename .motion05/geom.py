from pathlib import Path as P
import numpy as np, pickle, csv, math, json, gzip, base64,trimesh as tr
H=P('../.work-hubclamp')
R=P('../outputs/R2 250')
origin=np.array([-195.,140.0820323027551,-311.])
park=np.array([-195.004,153.251,-204.809])-origin
def en(arr):return base64.b64encode(arr.tobytes()).decode()
def de(b,t):return np.frombuffer(base64.b64decode(b),t).reshape(-1,3)
def mesh(r):return tr.Trimesh(de(r[1],'f'),de(r[2],'uint32'),process=False)
def encode(n,g,c,m,k=0):return [n,en(g.vertices.astype('f')),en(g.faces.astype('uint32')),c,m,k]
def classify(r):
 n,_,_,col,m,i=r
 if m=='gantry':
  if i in [1423,1425]:return 'belt'
  if 1969<=i<=1985:return 'head'
  if i>=1963 or i in [1709,1713,1719,1721,1723,1727] or (1594<=i<=1706 and 185<de(r[1],'f')[:,1].mean()+origin[1]<225 and abs(de(r[1],'f')[:,0].mean())<175):return 'beam'
 return m
def prep():
 import cadquery as cq
 def cm(o):
  v,f=o.tessellate(.035,.17)
  return tr.Trimesh([p.toTuple() for p in v],f,process=False)
 ref=pickle.load(open('../.working-wire-motion/newhead.pkl','rb'))
 h={n:tr.Trimesh(v,f,process=False) for n,(v,f)in ref.items() if not n.startswith('rail') and n not in ('31_57','35_0','35_1','35_2','35_3')}
 for k in ['31_3','31_7']:h[k]=cm(cq.Shape.importBrep('../.working-cpap/'+k+'.brep'))
 for i in [33,34]: h['4010 duct '+str(i)]=tr.load(next(R.glob(str(i)+' *.stl'))).apply_translation(-origin-park)
 a=[]
 for n,g in h.items():
  c='e14726' if n.startswith('32_0') else 'cc913a' if n=='31_55' else '147074' if n.startswith('35_') else '263b4b' if n.startswith('4010') or max(g.extents)>20 else 'a3b6c6'
  a.append(encode(n,g.apply_translation(park),c,'head'))
  if g.bounds[0,2]<119:print(n,g.bounds.round(3).ravel(),g.vertices[g.vertices[:,2].argmin()])
 for path,label in [(next((R/'39F Fixed stop').glob('39F Dual*.step')),'stop'),(R/'Nonplanar ducts/12032 pair - installed.step','cooling'),(R/'40 Balanced twin 12032.step','blowers'),(R/'50 BLDC tie deck.step','deck')]:
  parts=cq.importers.importStep(str(path)).val().Solids()
  print(label,len(parts))
  for i,g in enumerate(parts):
   v=cm(g).apply_translation(-origin)
   if i<3:print(v.bounds.round(2).ravel())
   a.append(encode(label+str(i),v,'e0753e' if label=='stop' else '354e5c',label))
 json.dump(a,open('head.json','w'))
if __name__=='__main__':prep()
