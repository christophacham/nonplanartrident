"""Produce local fit samples, an exploded front station and a size check."""
from library import *
from export import save
import trimesh as tm
import csv
def sample(name,g):
    folder=dest/'Fit parts';folder.mkdir(exist_ok=True)
    assert g.isValid() and len(g.Solids())==1
    e=g.translate(tuple(-bounds(g)[0]))
    cq.exporters.export(e,str(folder/(name+'.step')))
    e.exportStl(str(folder/(name+'.stl')),.008,.09,relative=False)
    solid=tm.load_mesh(folder/(name+'.stl'))
    # OCC emits one zero-area triangle at the pole of the spherical seat.
    keep=solid.area_faces>0.
    if not keep.all():
        solid.update_faces(keep)
        solid.remove_unreferenced_vertices()
        solid.export(folder/(name+'.stl'))
        solid=tm.load_mesh(folder/(name+'.stl'))
    assert abs(solid.volume/e.Volume()-1)<.004 and solid.is_watertight
    print(name,'watertight',solid.is_watertight,'volume',solid.is_volume,'size',solid.extents.round(2),flush=True)
    assert solid.is_volume
def exploded():
    shifts=[('Arm',0),('M3 heat',0),('HIWIN',34),('Rail',55),('Shoe',62),('Top clamp',107),('Clamp',135)]
    items=[('Arm',updated(stock_arm(0)),dark,'guide')]+list(cartridge())
    ass=cq.Assembly(name='V2 front left - exploded guide')
    for j,(name,g,col,k) in enumerate(items):
        off=next((v for n,v in shifts if name.startswith(n)),79)
        ass.add(g.translate((0,0,off)),name=f'{j+1:02d} {name}',color=cq.Color(*[v/255 for v in bytes.fromhex(col)]))
    save(ass,'V2 exploded - front left',len(items))
def check():
    # At level, check a 6 mm OD tool path down to each screw head.
    components=list(cartridge())
    arms=[updated(stock_arm(i)) for i in range(3)]
    for k,a in enumerate(arms):
        for s in (-12.,28.):
            for x in (screwxs[2:] if s<0 else screwxs[:2]):
                driver=post(x,0,-18.48,60,3.)
                for name,g in [('arm',a),('block',vendor()[1].translate((s,0,0)))]:
                    assert overlap(g,driver)<.0001,(k,x,s,name)
        for x,y in corners:
            driver=post(x,y,8.01,60,3.)
            for n,g,c,m in components:
                if m=='stud':assert overlap(g,driver)<.0001,(k,x,y,n)
        for s in [-14.5,-11.39,0,27.99,31.5]:
            for name,g,col,m in components:
                if m=='slide':
                    b=g.translate((s,0,0))
                    assert overlap(a,b)<.0001,(k,s,name)
    print('Level top access and stop positions passed.',flush=True)
    for k,g in enumerate(arms):sample(('01 Arm FL','02 Arm FR','03 Arm rear')[k],g)
    sample('04 Seat x3',lower())
    # Print flat on the outside top face. Support pockets in the counterbores as needed.
    sample('05 Top clamp x3',lid().rotate(zero,(1,0,0),180))
if __name__=='__main__':check();exploded()
