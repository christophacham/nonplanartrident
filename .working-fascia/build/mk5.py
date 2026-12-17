from pathlib import Path
s=Path('bb4.py').read_text()
s=s.replace("if not black:return loadb('openrear')","if not black:return loadb('reform')").replace("'unpainted.brep'","'reformblack.brep'")
s=s.replace('-525.1,r','-523.0,r').replace('-525.35,','-525.06,')
s=s.replace('(12,-520.4),(-25,-557.4),(-80,-557.4)','(12,-522.85),(-25,-559.85),(-80,-559.85)').replace('(150,12),(65,-73)','(149.15,12),(65,-72.15)')
s=s.replace('if not Path(\'reformblack.brep\').exists():original()',"""if not Path('reformblack.brep').exists():
  for base,t in [('openrear','reform'),('unpainted','reformblack')]:
   u=loadb(base)
   k=u.cut(box(-190,-44,-120,65,-610,-490))
   k=k.fuse(k.cut(box(-180,44,-120,65,-610,-490)).mirror('YZ')).clean()
   # Restore the shallow rest for the USB jackets.
   land=across(-137,-96,[(-12.8,-581.6),(-5.6,-574.4),(9.1,-574.4),(10,-575.3),(10,-579.6),(2,-581.5)])
   k=k.fuse(land).clean()
   k.exportBrep(t+'.brep')""")
Path('bb5.py').write_text(s)
