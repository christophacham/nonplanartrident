from util import *
s,r,l,h=load(51);a=load(52)
def report(s,lim):
 for i,f in sorted(enumerate(s.Faces()),key=lambda a:-a[1].Area()):
  if f.Area()<lim:break
  print(i,round(f.Area(),1),f.geomType(),np.round(f.normalAt().toTuple(),3),*bb(f))
if __name__=='__main__':
 report(s,350)
 report(a[-1],70)
 report(l,500)
