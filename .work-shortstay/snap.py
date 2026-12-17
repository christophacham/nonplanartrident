from route import *
from routing import hook,bendctrl,dval
def wire(m):
 from scipy.optimize import brentq
 h=m['z2'][1][2]
 p=bendctrl(m,dval(m))
 vec=cq.Vector
 def curve(seq):return cq.Edge.makeBezier([vec(*q) for q in seq])
 def line(q,b):return cq.Edge.makeLine(vec(*q),vec(*b))
 def arc(a,b,c):return cq.Edge.makeThreePointArc(*[vec(*q)for q in [a,b,c]])
 z=-295.25+h*.5
 a=[-248,364.05,h-344];b=[-248,364.05,z];c=[-305,364.05,z];d=[-305,364.05,-418]
 t=28.5/2**.5
 end=[-269.95,373.3,-488]
 es=[curve(p[:4]),curve(p[3:]),curve(hook(m)),line(a,b),arc(b,[-276.5,364.05,z+28.5],c),line(c,d),curve([d,[-305,364.05,-448],[-269.95,373.3,-456],end]),line(end,[-269.95,373.3,-523.8])]
 W=cq.Wire.assembleEdges(es)
 sec=cq.Wire.makeCircle(4.25,es[0].startPoint(),es[0].tangentAt(0))
 g=cq.Solid.sweep(sec,[],W,True,False,transitionMode='transformed')
 print('sleeve',g.isValid(),round(g.Volume(),2),W.Length(),len(g.Solids()))
 return g
def collect(args=(20,5,0)):
 m=pos(*args);body=[]
 for typ in ['lift','extras','housing','deck','bay']:
  for j,(n,c,mot,layer,g) in enumerate(groups(typ)):
   if layer=='lid':continue
   if n.startswith('Bed fitting R20 '):c='284556'
   if layer=='gap':n='CHECK No fork seat '+n


   body.append((n,install(g,m[mot]),c,layer))
 for n,g,c,mo in active():

  body.append((n,install(g,m[mo]),c,'leads'))
 body.append(('Moving bundle 8.5',wire(m),'0ab9a2','flex'))
 return body
if __name__=='__main__':
 for args in [(20,5,0),(0,0,0),(30,90,0)]:wire(pos(*args))
