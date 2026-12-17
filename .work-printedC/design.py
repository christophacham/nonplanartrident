from pathlib import Path
q=Path('old.py').read_text().split('@lru_cache(None)\ndef arm_pair')[0]
q=q.replace(".work-pivotC",".work-printedC").replace("250/Crossbow C","250/Printed Crossbow C")
q=q.replace('2.65,89.15),(24.25,7.65,135.65)','1.68,88.88),(24.25,6.80,135.85)').replace('9.13,1.7','9.13,0.7')
q=q.replace('23,96.00),(9.4,96.00),(5.2,98.25)],4.5,3.05','23,96.00),(9.4,96.00),(5.2,98.25)],3.6,3.1')
q=q.replace('7.58,1.10,1.62','6.72,1.10,1.62').replace('7.48,z0),(19.75,9.97','6.62,z0),(19.75,9.12')
q=q.replace('solid=drill(solid,shaftX,z,5.51 if pilot else 5.969,10.4,2.2 if pilot else 2.501)','solid=drill(solid,shaftX,z,1.1,6.23 if pilot else 5.681,2.2 if pilot else 2.501)')
q=q.replace('place(motor(),2)','place(motor(),2).translate((0,-.85,0))').replace('M3 x 6 ear','M3 x 8 ear').replace('10.83,z),Y,1.49,6','9.98,z),Y,1.49,8').replace('10.03,z','9.18,z').replace('insert(shaftX,5.97','insert(shaftX,1.68')
q=q.replace('for n,o,c in fixed()[6:8]:g.append((n,place(o,2),c))',"""g.append(('Factory spline envelope',tube((shaftX,16.6,107),Y,2.38,.94,2.19),brass))
 g.append(('Horn retaining screw - confirm',screw((shaftX,20.60,107),Y,.90,3.95,2.,1.18,.77),steel))""")
Path('prod.py').write_text(q)
