from inspectbase import *
a=near()
o=a[9]
# Transfer the R2 side's socket, cut the front face as one piece with the foot.
# Right skirt socket rotated into front. The skirt member has the same 12.5 mm projection.
src=o.mirror((1,1,0)).translate((197,195,0))
print(bb(src))
# transition entirely outside the round pocket in native corner material
patch=src.intersect(block(155,197,-10.01,-6.6,-586.01,-519.99))
print('patch',len(patch.Solids()),*bb(patch))
for n in [9,14]:
 t=a[n]
 face=patch if n==9 else patch.mirror('YZ')
 join=t.fuse(face).clean()
 print('foot',n,join.isValid(),len(join.Solids()),join.Volume()-t.Volume())
 join.exportBrep(f'foot{n}.brep')
 mesh(join,'foot'+str(n))
# Keep the two end docking profiles in the original plane and trim the concealed end depth for the hardware
s=c.Shape.importBrep('donor.brep')
s=s.intersect(block(76.3,176,-10.1,10.03,-587,-519.90)).clean()
print('donor',s.isValid(),len(s.Solids()),*bb(s))
s.exportBrep('crop.brep')
mesh(s,'crop')
