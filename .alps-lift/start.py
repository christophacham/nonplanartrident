from pathlib import Path
p=Path('../.npchanger-review')
s=(p/'geom.py').read_text()
s=s[:s.index('def cart(')]+s[s.index('def dock():'):s.index("if __name__=='__main__':")]
s=s.replace("Toolchanger review","HeatCore ALPS lift").replace("codes='BZHMP'","codes='01234'").replace("root=here.parent","root=here.parent\nbase=root/'.npchanger-review'")
s=s.replace("pickle.load(open(here/","pickle.load(open((base if k in ['side','fan0','fan1'] else here)/")
s=s.replace("class Group(list):","""class Group(list):
 def __init__(self,*args):
  super().__init__(*args);self.cad=[]
""")
s=s.replace("   vs,fs=m.tessellate", "   self.cad.append((name,col,m))\n   vs,fs=m.tessellate")
s=s.replace('  for n,c,m in o:self.append','  for n,c,g in getattr(o,"cad",[]):self.cad.append((prefix+n,c,g.translate(tuple(p))))\n  for n,c,m in o:self.append')
s=s.replace('self.put(name,col,tm.creation.cylinder(radius=r,segment=np.array([p,q]),sections=a))',"""v=cq.Vector(*q)-cq.Vector(*p)
  shape=cq.Solid.makeCylinder(r,v.Length,cq.Vector(*p),v.normalized())
  if a==6 and abs(v.normalized().y)>.99:shape=cq.Workplane('XZ',origin=p).polygon(6,2*r).extrude(-v.y).val()
  self.put(name,col,shape)""")
s=s.replace("q=get('side')","q=cq.Shape.importBrep(str(root/'.working-integral/sideR.brep')).translate((0,0,.639799))").replace("q.copy().apply_scale([-1.,1.,1.])","q.mirror('YZ')")
s=s.replace("a.cube('Receiver',gray,(0,22.75,61.5),(36,4.5,83),4)","a.put('Receiver',gray,box((0,22.75,61.5),(36,4.5,83),4).cut(cq.Solid.makeCylinder(6,12,(-5,17,87),(0,1,0))))")
s=s.replace("a.cube('Shoe',black,(0,-24,-2.55),(12,53,3.6),1.4,'Z')","""a.cube('Nozzle tray',gray,(0,-11.8,-4.15),(14,54,3),1.4,'Z')""").replace("a.cube('Wipe pad',copper,(0,-2,-.42),(12,11,.84),.4,'Z')","""a.cube('Catch foil',copper,(0,-1,-2.32),(12,15,.64),.3,'Z')
 a.cube('Wiper carrier',black,(0,10,-2.15),(14,6,1.0),.45,'Z')
 for y in (9,11):a.cube('Compliant wiper',teal,(0,y,-.70),(11,.7,1.90),.22,'Z')""")
s=s.replace("(j*169.5,-42,98),(7.7,18,20)","(j*169.35,-42,98),(7.90,18,20)")
s=s.replace("a.cube('Brake drive',black,(199,37,322),(33,35,35),3.3,'X')","""a.cube('Brake drive',black,(199,37,322),(33,35,35),3.3,'X')
  for j in [-1,1]:
   a.cube('Upper guide support',dark,(j*179,25,375),(11,15,96),1.3,'Z')
   a.cube('Comb reach',gray,(j*179,77,420),(11,113,12),1.4,'Y')
   a.cube('Corner cap',red,(j*179,125,420),(15,19,15),2,'Y')
   a.cube('Travel stop',red,(j*169.75,21,85.95),(8.2,14,3.2),.8,'X')
   a.cube('Stop foot',steel,(j*176.2,22,86.1),(9,13,3.1),.6,'Y')
   a.pin('Support boss',gray,(j*178,23,94),(j*178,36,94),2.8)
   a.cube('Index pickup',teal,(j*178,30,300),(9,5,9),1.25)
   for z1 in [102,183,238,310]:a.bolt(j*179,12,z1)
  comb=box((0,125,420),(348,19,8),1.7,'X')
  for x in tips:
   for u,v,r in [(x,125,3.85),(x+9,126,4.38)]:
    comb=comb.cut(cq.Solid.makeCylinder(r,12,(u,v,414)))
    a.put('Sliding guide',teal if u==x else gold,cq.Solid.makeCylinder(r-.1,10,(u,v,415)).cut(cq.Solid.makeCylinder(r-1.2,12,(u,v,414))))
  a.put('Overhead guide',dark,comb)
""")
s=s.replace(" def wire(self,n,c,p,r,steps=38,ribs=0):\n  self.put(n,c,hose(p,r,steps,ribs))",""" def wire(self,n,c,p,r,steps=38,ribs=0):
  self.put(n,c,hose(p,r,steps,ribs))
  if n in ['Proposed rear manifold','Rear inlet']:
   path=cq.Workplane().spline(p).val()
   pl=cq.Plane(origin=p[0],normal=path.tangentAt(0))
   g=cq.Workplane(pl).circle(r).sweep(path,isFrenet=False).val()
   self.cad.append((n,c,g))""")
Path('geom.py').write_text(s)
s=(p/'render.py').read_text().split('def setup(')[0].replace("out.parent/'T-frame", "out.parent/'T-frame")
Path('render.py').write_text(s)
for f in ['studio.py','check.py']:Path(f).write_text((p/f).read_text())
