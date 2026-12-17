from render import *
def dump(n,g,eye,pt,h,dim):
 f=here/(n+'.gp')
 pickle.dump(({k:{c:(m.vertices.view(np.ndarray).astype('f'),m.faces.view(np.ndarray).astype('i'),m.vertex_normals.view(np.ndarray).astype('f')) for c,m in d.items()} for k,d in g.items()},eye,pt,h,dim),open(f,'wb'),protocol=4)
if __name__=='__main__':
 b=get('B')
 g={'Core and seat':group(b.filtered(lambda n:n.startswith('Core') or n.startswith('H2') or n.startswith('Seat') or n in ['Insulation reference','Collet','PTFE clip','Ferrule','Wire sleeve','Harness strain relief'])), 'Service wires':group(b.filtered(lambda n:'lead' in n or 'plug' in n or 'Loom' in n or 'Fan return' in n)), 'Feeds':feed((0,0,0),'Lift',end=True)}
 dump('loom',g,[1,.57,.19],[0,1,55],175,(900,1220))
 glb(g,out/'H2 wiring path.glb')
 g=single(71);dump('away',g,[1,-.85,.38],[0,-18,73],185,(1550,1140))
 g=single();dump('together',g,[.46,-1,.245],[0,7,72],176,(1180,1140))
 g=single(71);glb(g,out/'Cartridge and shared head.glb')
 for v in ['Lift','Tray']:
  g=setup(v,1,0,99,True);glb(g,out/(v+' - parked.glb'))
  dump('up'+v,g,[.61,-1,.49],[0,103,125] if v=='Lift' else [0,60,67],565 if v=='Lift' else 462,(1540,1160))
 g=setup('Lift',0,0,70,False);dump('pickup',g,[.55,-1,.44],[0,71,87],269,(1720,960))
 g=setup('Lift',0,0,0,True);glb(g,out/'Lift - transfer.glb')
