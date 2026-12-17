from make import *
def cylinder(y,z,r,h):return cq.Solid.makeCylinder(r,h,(20.8,y,z),(0,1,0))
def hardware():
    return cq.Compound.makeCompound([cylinder(10.60,z,2.50,4).cut(cylinder(10.5,z,1.275,4.2)) for z in (39.,60.)])
def pad(z):
    # Rear M3 rail land, bores run parallel to the removal axis.
    p=cq.Workplane().box(7.9,6.,9.8).edges('|Y').fillet(3.4).val().translate((20.8,11.6,z))
    return p
def mount(k,report=True):
    wall,air=[cq.Shape.importBrep(str(OUT/(k+'-'+tag+'.brep'))) for tag in ('wall','air')]
    holes=[]
    for z in (39.,60.):
        p=pad(z)
        holes.append(cylinder(10.05,z,2.2,5.))
        # Keep the support clear of the flow path even where the outer skin curves.
        cover=p.cut(air)
        wall=wall.fuse(cover)
        if report: print(k,'pad embedded',z,p.Volume()-cover.Volume(),'pilot to air',holes[-1].distance(air),flush=True)
    wall=wall.cut(*holes).clean()
    assert wall.isValid() and len(wall.Solids())==1
    print('finished',k,wall.Volume(),flush=True)
    wall.exportBrep(str(OUT/(k+'-fitted.brep')))
    wall.exportStl(str(OUT/(k+'-fitted.stl')),tolerance=.01,angularTolerance=.1,relative=False)
    g=hardware()
    g.exportBrep(str(OUT/'inserts.brep'))
    return wall,air
if __name__=='__main__':
 for k in sys.argv[1:]:mount(k)
