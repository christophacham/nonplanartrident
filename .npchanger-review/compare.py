from stages import *
g={}
for i,k in enumerate('BZHMPXG'):
 x=(i-3)*51
 g[k+' cassette']=shift(part(k),[x,0,0]);g[k+' lines']=feed([x,0,0],'Lift',False,True)
glb(g,out/'Seven cartridge concepts.glb')
dump('all',g,[.16,-1,.025],[0,0,58],134,(2340,830))
g=setup('Tray',0,0,45,False)
g2={k:v for k,v in g.items() if not k.startswith(('Tool 3','Tool 4','Tool 5','Feed 3','Feed 4','Feed 5'))}
glb(g2,out/'B - first two tools.glb')
dump('two',g2,[-.65,-1,.47],[-18,27,80],240,(1680,868))
