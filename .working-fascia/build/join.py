from generate import *
def loadb(f):return c.Shape.importBrep(f+'.brep')
def savebody(b,name):
 b.exportBrep(name+'.brep');b.exportStl(name+'.stl',tolerance=.026,angularTolerance=.115)
def assembly():
 b=loadb('core')
 w=loadb('side')
 # Hide the shell perfectly behind the web and merge the wall into the liner.
 trim=loft('trim').mirror('YZ')
 b=status('trim shell',b.cut(trim).clean())
 b=status('wings',b.fuse(w,w.mirror('YZ')).clean())
 cuts=[box(-93,-81,-54,-46,-590,-580.5)]
 for i in [-1,1]:
  cuts.append(drill(147*i,0,-591,-526,3.16))
  cuts.append(drill(86*i,0,-591,-526,3.55))
  cuts.append(box(*span(i,93,126),-5.9,1.3,-590,-581.8))
 b=status('drivers',b.cut(*cuts).clean())
 for i,s in enumerate(b.Solids()):show(i,s)
 b=max(b.Solids(),key=lambda a:a.Volume())
 red=strip(.4,1.05,[(-71,92.48),(71,92.48),(68.45,95.02),(-68.45,95.02)])
 full=status('front',b.fuse(red).clean())
 savebody(full,'full')
 savebody(b,'main')
 savebody(strip(.45,1.05,[(-71,92.48),(71,92.48),(68.45,95.02),(-68.45,95.02)]),'accent')
 full.translate((-195,0,0)).exportStep('front.step')
if __name__=='__main__':assembly()
