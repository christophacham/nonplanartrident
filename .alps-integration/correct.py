from pathlib import Path
s=Path('rev1.py').read_text()
s=s.replace(' b=b.cut(CY(-5,18,87,6.17,12))',''' # Planar gearbox seat and assembly access to latch pivots.
 b=b.cut(box((0,31.1,84.2),(48.,11.2,33.6)))
 for side in [-1,1]:
  b=b.cut(box((side*21.85,19.8,85),(12.55,7.24,10.04)))
  b=b.cut(C(side*19.35,19.7,93.275,2.38,2.9))
 b=b.cut(CY(-5,18,87,6.17,12))''')
s=s.replace('s*17.94,6.25,85),(5.97,2.84','s*18.24,6.30,85),(5.80,2.85')
s=s.replace("return {'Seat':mount()",'''f=Group();f.put('15 mm CPAP Y header',dark,read('fork.brep'))
 return {'Manifold':f,'Seat':mount()''')
s=s.replace("v='D'","v='I'").replace("else 'D'","else 'I'")
Path('receiver.py').write_text(s)
