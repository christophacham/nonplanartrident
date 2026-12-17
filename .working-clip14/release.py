from clips import *
import pickle
outdir=base.parent/'outputs/R2 250/V14 inside clips'
if __name__=='__main__':
 a=clip()
 a=a.translate((0,1.42,0))
 f=outdir/'2020 push-in wire clip.stl'
 a.exportStl(str(f),tolerance=.009,angularTolerance=.1,relative=False)
 m=tm.load(f)
 print('STL',m.is_volume,m.is_watertight,m.extents, len(m.split()))
 assert m.is_volume and m.is_watertight and len(m.split())==1
 a.exportStep(str(outdir/'2020 push-in wire clip.step'))
 kit=cq.Assembly(name='Inside wire retainers')
 for j,(n,g,c) in enumerate(harness()):
  kit.add(g.Solids()[0],name=n,color=cq.Color(*(z/255 for z in bytes.fromhex(c))))
 stp=outdir/'37 Internal servo lead and 2020 clips.step'
 kit.export(str(stp),write_pcurves=True)
 q=cq.importers.importStep(str(stp)).val().Solids()
 print('Kit',len(q),[v.isValid() for v in q]);assert len(q)==7 and all(v.isValid() for v in q)
