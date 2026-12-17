from new import *
# Enclosed diagonal braces tie the rod channels to the outer skin.
def tunnel(r,w=13.0,b=-29.0,c=4.6,h=-12.8,start=None):
 x=start if start else (-67 if r else -40)
 prof=[(-w,b),(w,b),(w,h-w+c),(c,h),(-c,h),(-w,h-w+c)]
 return poly('YZ',prof,x,50,1.1)
def highcells(r,outer=13.05,inner=7.65):
 for s in [-1,1]:
  yield poly('YZ',[(s*y,z) for y,z in [(inner,-10.8),(9.3,-8.0),(outer,-6.9),(outer,-16.65)]],-34,39.3,.7)
def brace(x,th=2.2,angle=0.,size=8.5):
 b=poly('YZ',[(-14,-30.),(14,-30.),(14,-12.2),(-14,-12.2)],-th/2,th/2)
 hole=poly('YZ',[(-size,-26.8),(size,-26.8),(size,-22.8),(2.5,-16.2),(-2.5,-16.2),(-size,-22.8)],-3,3,1.25)
 return b.cut(hole).rotate((0,0,0),(0,0,1),angle).translate((x,0,0))
def trim(g,r,xs=[(26,2.4,0)]):
 v=tunnel(r)
 for x,h,a in xs:v=v.cut(brace(x,h,a))
 return one(g.cut(v,*highcells(r)))
def slab(xy,bot,top,r=.85):
 return poly('XY',xy,bot,top,r)
def line(a,b,width,bot,top):
 x,y=a;dx,dy=b[0]-x,b[1]-y
 nx,ny=-dy/math.hypot(dx,dy),dx/math.hypot(dx,dy)
 w=width/2
 return slab([(u+nx*w*s,v+ny*w*s) for (u,v),s in [(a,1),(b,1),(b,-1),(a,-1)]],bot,top,.93*w)
def save(g,name,k):
 print(name,k,round(g.Volume()),len(g.Faces()),flush=True)
 g.exportBrep(f'{name}{k}.brep')
 g.exportStl(f'{name}{k}.stl',.014,.11,relative=False)
def make(name,func):
 for k in [0,2]:
  g=func(name,k==2);save(g,name,k)
  if k==0:save(one(g.mirror('XZ')),name,1)
