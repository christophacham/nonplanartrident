s=open('pivot.py').read()
p=s.index(' front=front.cut')
q=s.index(' for i,(p,d) in enumerate(zip(P,D)):',p)
s=s[:p]+''' front=front.cut(cq.Solid.makeCylinder(3.675,22,(0,-96,46),(0,1,0)))
 yield 'Front 2020',front,'slate'
 stem=move(spin(slotbar(232),yaxis),(0,-75,46)).cut(cq.Solid.makeCylinder(2.5,14,(0,-76,46),(0,1,0)))
 yield 'Stock 232 stem',stem,'slate'
 yield 'Centre joint bolt',move(tube(0,0,-2.5,0,4.25).fuse(tube(0,0,0,12,2.5)).rotate((0,0,0),(1,0,0),-90),(0,-77,46)),'gold'
''' +s[q:]
open('pivot.py','w').write(s)
