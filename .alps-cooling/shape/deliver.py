"""Rebuild and export neutral, tip-local parts plus assembly-coordinate alternatives."""
from mount import *
import shutil
base=OUT.parent.parent
dest=base/'outputs/R2 250/ALPS cooling'
folders={'F':'Variant F - high flow','I':'Variant I - wider outlets','J':'Variant J - balanced'}
COLOR={'left':cq.Color(.20,.25,.29),'right':cq.Color(.20,.25,.29)}
def export(k):
 folder=dest/folders[k];folder.mkdir(exist_ok=True,parents=True)
 p=OUT/(k+'-fitted.brep')
 if not p.exists():mount(k)
 right=cq.Shape.importBrep(str(p));air=cq.Shape.importBrep(str(OUT/(k+'-air.brep')))
 assert right.isValid() and air.isValid()
 g=hardware()
 for q,t in [(right,'right'),(air,'right-air'),(g,'inserts')] if k=='F' else []:
  q.exportBrep(str(OUT/(t+'.brep')))
 frame=[('Tip',np.zeros(3)),('R2',np.array([-195.,153.251,-215.45]))]
 for name,delta in frame:
  c=cq.Assembly(name='ALPS cooling - '+name)
  v=cq.Assembly(name='Test volume - '+name)
  for label,shape,cavity in [('Right',right,air),('Left',right.mirror('YZ'),air.mirror('YZ'))]:
   print('solids',label,len(shape.Solids()),'vol',shape.Volume())
   color=COLOR[label.lower()]
   c.add(shape.translate(tuple(delta)),name=label+' printed branch '+k,color=color)
   v.add(cavity.translate(tuple(delta)),name=label+' ideal passage '+k,color=cq.Color(.02,.67,.62))
   if name=='Tip':
    s=folder/(label+' branch.step')
    cq.exporters.export(shape,str(s))
    shape.exportStl(str(folder/(label+' branch.stl')),tolerance=.01,angularTolerance=.1,relative=False)
  for asm,fn in [(c,'Ducts'),(v,'Internal air')]:
   f=folder/(fn+' - '+name+' coordinates.step')
   asm.export(str(f),write_pcurves=False)
   s=cq.importers.importStep(str(f)).val()
   assert len(s.Solids())==2 and s.isValid()
   print(f.name,len(s.Solids()),s.isValid(),flush=True)
 print('through, STEP validated')
if __name__=='__main__':export(sys.argv[1])
