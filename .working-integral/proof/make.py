from crown import bridge
from seam import cut
from detail import *
def generate():
 save(upper9(),'passupper9')
 q=bridge()
 save(q,'crown')
 cut('C1',.233,7.25,0)
 # Set the bore position and slot geometry in refine.py under R.
 g=deco(finish(build('R'))).cut(box((-52,14.5948,1),(52,16,122)),tol=.000001).clean()
 bodies=[('Left side',g.mirror('YZ')),('Right side',g),('Inlet front',read('C10')),('Inlet rear',read('C11'))]
 a=cq.Assembly(name='Integrated CPAP')
 for n,item in bodies:
  assert item.isValid() and len(item.Solids())==1
  a.add(item.Solids()[0].translate(tuple(origin)),name=n,color=cq.Color(.16,.18,.21))
 a.export('Rebuilt four parts.step',write_pcurves=False)
 s=cq.importers.importStep('Rebuilt four parts.step').val().Solids()
 print('Reloaded',len(s),'solids')
 assert len(s)==4 and all(k.isValid() for k in s)
if __name__=='__main__':generate()
