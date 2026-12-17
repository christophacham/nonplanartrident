from geo import *
def zipband(y):
 # Twinned low voltage breakouts share the last two guides before the boot.
 u=box((-256.65,y-1.25,-546.7),(-249.35,y+1.25,-537.3),1.68,'Y')
 v=box((-255.95,y-2,-546.0),(-250.05,y+2,-538.0),.98,'Y')
 w=box((-256.9,y-1.8,-547.25),(-253.2,y+1.8,-545.97),.39,'Y')
 return u.cut(v).fuse(w).clean()
def added():
 return [('Signal loom tie '+str(yy),zipband(yy),'677988') for yy in [352,334]]

def rebuild():
 out=Path('Rebuilt')
 out.mkdir(exist_ok=True)
 a=list(assembly())+added()
 export(a,'29M MultiHead Zero',out/'29M MultiHead Zero.step')
 for n,g in [('G rail adapter',side().rotate((0,0,0),(0,1,0),90)),('Twin lead stay',support())]:
  g=g.translate(tuple(-bounds(g).mean(0)*[1,1,0]-bounds(g)[0]*[0,0,1]))
  g.exportStl(str(out/(n+'.stl')),.009,.1,relative=False)
if __name__=='__main__':rebuild()
