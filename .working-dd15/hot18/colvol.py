from cfg import *
def vol(ga,gb):
 try:
  g=ga.intersect(gb,tol=.00001)
  return round(g.Volume(),5),[box(t).round(3) for t in g.Solids() if t.Volume()>.005][:3]
 except Exception as e:return str(e)
for m in ['stock42','mC','mR']:
 for n in ['stock10','../flush','stock19','stock45',{'stock42':'sD','mC':'sC','mR':'sR'}[m]]:
  print(m,n,vol(rd(m),rd(n)),flush=True)
for i,j in [('dh0','stock10'),('bbodyfix','stock42'),('bbodyfix','stock10')]:
 print(i,j,vol(rd(i),rd(j)),flush=True)
