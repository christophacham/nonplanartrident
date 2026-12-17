from skin import *
def bottom(k,t=1.25):
 p=path(k,t)[:5]
 return octs(p)
if __name__=='__main__':
 for k in sys.argv[1:]:
  g=bottom(k)
  g.exportStl(str(home/'cfd'/('out'+k+'.stl')),tolerance=.025,angularTolerance=.12,relative=False)
  print(k,g.isValid(),bounds(g))
