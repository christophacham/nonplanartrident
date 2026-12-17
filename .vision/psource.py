from pathlib import Path
o=Path('../outputs/R2 250/Rear camera 73')
z=Path('zem.py').read_text()
p=Path('pmodel.py').read_text()
lib=z[z.index('X,Y,Z='):z.index('out=')]+z[z.index('metal='):z.index('def axes(')]+z[z.index('def plane('):z.index('def cradle(')]+z[z.index('def screws('):z.index('def meshes(')]+z[z.index('def box('):z.index('def check(')]
s='"""73 Rear camera. Run with CadQuery 2.8.0, NumPy 2.5.5 and trimesh 5.2.5. All dimensions in millimetres."""\n'+p[p.index('from pathlib'):p.index('out=')]+lib+p[p.index('out='):]
s=s.replace("Path('../outputs/R2 250/Rear camera 73')","Path('Generated')").replace(" rail=cq.Shape.importBrep('../.feed43/motion/corner/frame273.brep')",'').replace(",'rail',round(g.intersect(rail).Volume(),6)",'').replace(" pickle.dump(rec,open('p73.pkl','wb'))",'')
(o/'Build 73.py').write_text(s)
