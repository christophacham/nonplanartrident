from pathlib import Path
import os
s=(Path(os.environ['CP'])/'Source/package_caps.py').read_text().replace('from cap import','from structure import').replace("for n,g,c,m in [*mount_new(1),*mech(1)]","for n,g,c,m in (replace_station(row,1) for row in [*mount_new(1),*mech(1)])")
s=s.replace('def art():',"""    for n,geom in [('Front left fork',formed(0)),('Front right fork',formed(1)),('Rear fork',formed(2)),('Carrier x3 aluminium',carrier())]:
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
def art():""")
(Path(os.environ['REV'])/'Source'/'build.py').write_text(s)
