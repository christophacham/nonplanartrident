from restore import *
def unbroken(i):
 o,x,s,y,z,shift=calc(i)
 a,b=sorted([x+2*s,x-22*s])
 tools=[];donors=[]
 for p in [0,50,75,125]:
  h=[box(a,b,y+p-6.3,y+p+6.3,-533.1,-520.5),box(a,b,y+p-6.3,y+p+6.3,-581.98,-564.5)]
  tools+=h
  donors+=o.translate((0,25 if p==50 else -25,0)).intersect(c.Compound.makeCompound(h)).Solids()
 t=o.cut(*tools).fuse(*donors,tol=.0001)
 if t.clean().isValid():t=t.clean()
 print('shell',t.Volume(),t.isValid(),len(t.Solids()),flush=True)
 assert t.isValid() and len(t.Solids())==1
 t.exportBrep('plain%d.brep'%i)
 return t
def cyl(x,y,z,s,r,a,b):
 return c.Solid.makeCylinder(r,b-a,(x+s*a,y,z),(s,0,0))
def hidden(i):
 o=c.Shape.importBrep('plain%d.brep'%i) if Path('plain%d.brep'%i).exists() else unbroken(i)
 x=-380 if i==2 else -10.000599709
 s=1 if i==2 else -1
 Y=195 if i==2 else 195.375
 adds=[];cuts=[]
 for j in [-125,-75,0,75,125]:
  for z in ([-570.9218] if abs(j)==125 else [-532.9218,-570.9218]):
   adds.append(cyl(x,Y+j,z,s,4.65,-6.65,0))
   cuts.append(cyl(x,Y+j,z,s,2.3,-5.15,.5))
   cuts.append(c.Solid.makeCone(2.3,2.65,.35,(x-s*.35,Y+j,z),(s,0,0)))
 n=o.fuse(*adds).cut(*cuts)
 if n.clean().isValid():n=n.clean()
 print('new',n.isValid(),len(n.Solids()),flush=True)
 export(n,'tidySide%d'%i)
 return n
if __name__=='__main__':hidden(int(sys.argv[1]))
