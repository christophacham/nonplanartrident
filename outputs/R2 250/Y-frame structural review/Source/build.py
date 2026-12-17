from structure import *
from export4 import sg
from export_y import exploded as oldexplode
from render_y import resample,picture
import render_y
render_y.here=here
def explodednew(g):
    base=oldexplode(g)
    moved=[]
    for n,g,c,m,k in base:
        if 'Rail stop' in n:g=g.translate(tuple(-kin.Z*19))
        if 'Cap M3x' in n:g=g.translate(tuple(-kin.Z*36))
        moved.append((n,g,c,m,k))
    return moved
def table():
    p=stage_new()
    sg('5A Y-frame - rails and hub',p,out)
    sg('5C Y-frame - exploded',explodednew(p),out)
def lift():
    parts=revised()
    sg('5B Y-frame - adjustable lift',parts,out)
    sg('Y-frame lift - 20 deg',at(parts,20,5,0),out)
    with (out/'Body groups.csv').open('w',newline='')as f:
        w=csv.writer(f);w.writerow(['No','Part','Motion group','Station','X','Y','Z','Size X','Size Y','Size Z'])
        for i,(n,g,c,m,k)in enumerate(parts):
            bb=bounds(g)
            w.writerow([i+1,n,m,labels[k] if k>=0 else 'Common',*bb.mean(0).round(5),*(bb[1]-bb[0]).round(5)])
def fab():
    import trimesh
    g=flip(cap()).translate((0,0,27))
    print('Print body',bounds(g),g.Volume())
    stl=here/'Parts'/'02 Rail stop - print 6.stl'
    g.exportStl(str(stl),.01,.09,relative=False)
    cq.exporters.export(g,str(stl.with_suffix('.step')))
    t=trimesh.load_mesh(stl)
    assert t.is_volume and t.is_watertight and cq.importers.importStep(str(stl.with_suffix('.step'))).val().isValid()
    print('Print file verified')
    picture(resample([('rail stop',g,'ed7829','bed',1)]),'Rail stop',(.9,-.65,.86),(0,0,1),680,610,'f1f5f7',1.25)
    for n,geom in [('Front left fork',formed(0)),('Front right fork',formed(1)),('Rear fork',formed(2)),('Carrier x3 aluminium',carrier())]:
        geom=geom.translate(tuple(-bounds(geom)[0]))
        loc=here/'Parts'/'Joint'/n
        cq.exporters.export(geom,str(loc)+'.step')
        assert cq.importers.importStep(str(loc)+'.step').val().isValid()
        if 'fork' in n:
            geom.exportStl(str(loc)+'.stl',.01,.09,relative=False)
            obj=trimesh.load_mesh(str(loc)+'.stl')
            print(n,obj.is_volume,obj.is_watertight,flush=True)
            assert obj.is_volume
    scene=[('Existing',oldshoe().translate((0,-25,0)),'6b7c8b','block',0),('New',carrier().translate((0,25,0)),blue,'block',0)]
    picture(resample(scene),'Carrier comparison',(-.48,-.1,-1),(1,0,0),1230,570,'f1f5f7',1.12)
    picture(resample([('New',carrier(),blue,'block',0)]),'Carrier',(.68,-.96,-1),(0,0,1),870,705,'f1f5f7',1.13)
def art():
    local=[(n,g,c,m,1) for n,g,c,m in (replace_station(row,1) for row in [*mount_new(1),*mech(1)])if not n=='Z fork' and not m in ('z','eye')]
    sg('Front right - rail stops',local,out)
    sub=[r for r in local if 'Bed screw' not in r[0] and 'Stand-off' not in r[0] and 'Bed slot' not in r[0]]
    picture(resample(sub),'Rail caps',(.34,-1,-.80),(0,0,1),1280,565,'f1f5f7',1.10)
    top=stage_new()
    picture(resample(top),'Rails and stops',(.32,-1,.84),(0,0,1),1420,975)
    picture(resample(at(revised(),20,5,0)),'Under the bed',(-.16,-1,-1.05),(0,0,1),1330,920)
if __name__=='__main__':globals()[sys.argv[1]]()
