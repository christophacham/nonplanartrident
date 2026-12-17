from pathlib import Path
p=Path(__file__).with_name('service.py')
s=p.read_text().replace('@lru_cache(None)\ndef service(hardware=True):','''def inlet():
 # Split the cubic at the outlet for the molded hose end. The rigid entry
 # stays on the 19 OD straight at Y40 to Y50 in head coordinates.
 v=np.array([a0,a0+[0,44,0],p0+[47,0,0],p0])
 def head(t):
  u=v.copy();pts=[v[0]]
  for j in range(3):
   u=(1-t)*u[:-1]+t*u[1:]
   pts.append(u[0])
  return bez(*pts)
 block=Group()
 def P0(s):return a0+[0,s,0]
 body=sweep([ln(P0(-10),a0),head(.080)],11.8,9.57)
 block.put('Flex sleeve over manifold and hose','252D38',body)
 block.put('Manifold clamp band','D71C32',sweep([ln(P0(-8),P0(-4.3))],12.55,11.82))
 block.put('Flexible hose band','D71C32',sweep([head(.062).trim(.028/.062,1.)],12.55,11.82))
 return block
@lru_cache(None)
def service(hardware=True):''').replace(' if not hardware:return g\n',' if not hardware:return g\n g.attach(inlet())\n')
p.write_text(s)
