from geom import *
import cadquery as cq
a=[r for r in json.load(open('head.json'))if r[-2]!='cooling']
for f in [*sorted(R.glob('Industrial camera mounts/CAD/72*.step')),R/'Daylight B/80F Daylight flush.step',R/'M3 audit/20F Shared cable housing/20F Shared cable housing.step',R/'V41 Chainless beds/CAD/40B R2 clearance ducts.step']:
 s=cq.importers.importStep(str(f)).val();b=s.BoundingBox();print(f,len(s.Solids()),np.round([b.xmin,b.ymin,b.zmin,b.xmax,b.ymax,b.zmax],1))
 for i,g in enumerate(s.Solids()):
  v,t=g.tessellate(.08,.23);o=tr.Trimesh([q.toTuple() for q in v],t,process=False).apply_translation(-origin)
  a.append(encode(f.stem[:3]+' '+str(i),o,'efbf68' if f.stem.startswith('80') else '566c7b' if f.stem.startswith('72') else '2c4352','fixedkit'))
json.dump(a,open('installed.json','w'))
