from new import *
for j in [1,2,3]:
 g=cq.importers.importStep('kitK/R2 truss lift - level.step').val() if False else None
 if j<3:s=ax(-23,9,6.3 if j==2 else -6.3,-math.sqrt(7.5**2-6.3**2),1.5)
 else:s=box(-35.25,9,-5,5,-9.25,-6.25)
 s.exportStl(f'track{j}.stl',.01,.08,relative=False)
p=Path('images.py').read_text()
exec(p[p.index('exec(Path'):].replace("draw('half'","draw('track'"))
