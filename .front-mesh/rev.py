from pathlib import Path
s=Path("make.py").read_text().replace(' return [np.round',''' for i in (45,):
  hh[i]=hh[i].intersection(p.box(90.85,-580,145,-525))
 for i in (67,):
  hh[i]=hh[i].intersection(p.box(80,-529.45,145,-525))
 return [np.round''')
Path("make.py").write_text(s)
