from pathlib import Path
p=Path("twin.py")
if not Path("ref/first.py").exists():Path('ref/first.py').write_text(p.read_text())
s=Path('ref/first.py').read_text()
s=s.replace('k/N','(k/N+.17*k/N*(1.-k/N)*(1.-f))')
s=s.replace('max(.36,t)','max(.83,t)').replace('1.65,0','1.87,0').replace('(199,.028,.82','(199,.028,1.14')
s=s.replace('p=p.cut(box(-.5,27.9,6.3,63.7,191.,195.)).clean()','''# The inlet divider tips meet the fan plane and support the first roof line.
 p=p.clean()''')
s=s.replace('frame=frame.cut(slot)','''frame=frame.cut(slot)
 # A relief pocket behind the fan leaves a 2.8 mm continuous back skin.
 pocket=yz([(-61,93),(-37,74),(37,74),(61,93),(61,168),(38,188),(-38,188),(-61,168)],-6.2,-2,7)
 frame=frame.cut(pocket)
 # bevel the two long edges of the bay and the stand
 edges=[e for e in frame.Edges() if abs(e.Center().x-31.4)<.01 and abs(abs(e.Center().y)-70)<.01 and e.Length()>10]
 frame=frame.chamfer(1.7,None,edges)
 # leave a flat face on each side for the installed blower''')
s=s.replace('return p.clean()','''# Edge break around the shoulders, symmetric decorative flutes on the fascia
 edges=[e for e in p.Edges() if abs(e.Center().x-31.4)<.01 and abs(e.Center().y)>75 and e.Length()>50]
 p=p.chamfer(1.65,None,edges)
 for i in range(3):
  y=56.-i*8.2
  flute=yz([(y,212),(y+4,212),(y+37,259),(y+33,259)],30.4,32,1.28)
  p=p.cut(*pair(flute))
 return p.clean()''')
p.write_text(s)
