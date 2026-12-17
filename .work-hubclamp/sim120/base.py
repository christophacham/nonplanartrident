from pathlib import Path
import cadquery as cq,os,time
p=Path('sim120')
a=cq.importers.importStep(str(Path(os.environ['R'])/'10 R2 chassis.step')).val().Solids();print(len(a),flush=True)
with open(p/'bounds','w') as f:
 for i,g in enumerate(a):
    b=g.BoundingBox()
    print(i,*(round(x,3)for x in [b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax,g.Volume()]),file=f)
    if max(b.xlen,b.ylen,b.zlen)>15:g.exportBrep(str(p/f'{i}.brep'))
