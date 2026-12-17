from blend import *
import trimesh as tm
def solid():
 g=read('sunk4')
 out=cut(g)
 assert out.isValid() and len(out.Solids())==1
 test(out,'new')
 a=tm.load('new.stl')
 print('mesh',a.is_volume,a.euler_number,a.body_count, np.sum(~a.nondegenerate_faces()),a.volume,flush=True)
 print('before',g.Volume(),flush=True)
 t=out.clean()
 print('clean',t.isValid(),len(t.Solids()),flush=True)
 if t.isValid():out=t
 out.exportBrep('newsolid.brep')
 q.exporters.export(out,'rear.step')
 r=q.importers.importStep('rear.step').val()
 print('reimport',r.isValid(),len(r.Solids()),r.Volume(),flush=True)
if __name__=='__main__': solid()
