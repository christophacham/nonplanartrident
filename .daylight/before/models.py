import cadquery as cq,json,numpy as np
from pathlib import Path
from scipy.spatial.transform import Rotation
out=Path('../outputs/R2 250/Daylight')
boards=json.load(open('pcb.json'))
def make(l):
 r=boards[str(l)];h=l/2
 chain=[(-h,-3.18),(-h+4,-5.5),(h-4,-5.5),(h,-3.18),(h,3.18),(h-4,5.5),(-h+4,5.5),(-h,3.18)]
 g=cq.Workplane('XY',origin=(0,0,-2)).polyline(chain).close().extrude(1.6).faces('>Z').workplane().pushPoints(r['MountingHole']).hole(3.2).val()
 blocks=[]
 for k,dim in [('LED',(2.8,3.5,.85)),('R',(2.5,3.2,.6)),('PinHeader',(3,5.08,3.2))]:
  for x,y in r[k]:
   if k=='PinHeader':y=0
   blocks.append(cq.Workplane().box(*dim).translate((x,y,dim[-1]/2-.4)).val())
 s=g.fuse(*blocks)
 assert s.isValid() and len(s.Solids())==1
 return s.Solids()[0]
models={l:make(l)for l in [158,270,370]}
for l,s in models.items():cq.exporters.export(s,str(out/f'Daylight {l}.step'))
lib=cq.Assembly(name='Daylight - reference')
for l,s in models.items():lib.add(s,name=f'Daylight {l} mm',loc=cq.Location((0,{158:30,270:0,370:-30}[l],0)),color=cq.Color(.94,.78,.32))
lib.export(str(out/'74 Daylight - 158 270 370.step'))
st=json.load(open('options.json'))
study=cq.Assembly(name='75 Daylight - aiming study')
for k,name,color in [('Wing-414-54','Left offset','ffaf18'),('Spool side','Right rail','ffaf18'),('Visor','Optional front','00c9c1')]:
 c,a,n,t=st[k]
 g=models[270].moved(cq.Plane(tuple(c),tuple(a),tuple(n)).location)
 study.add(g,name=name,color=cq.Color(*[i/255 for i in bytes.fromhex(color)]))
study.export(str(out/'75 Daylight - aiming study.step'))
for g in cq.importers.importStep(str(out/'75 Daylight - aiming study.step')).solids().vals():print(g.Center(),g.isValid())
