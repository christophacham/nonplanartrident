exec(open('check.py').read().split('def testfixed')[0])
os.chdir('../Close')
L=group()
for j,(n,g,c) in enumerate(L[1]):
 b=bounds(g)+[195,195,155.8,155.8,137.55+115,137.55+115]
 if b[0]<35 and b[3]>40:print(j,n,b)
g=L[1][0][1]
H=one(cq.Shape.importBrep('../Dual/twin.brep'))
for y in [169.5,179.5,181.0,182.0]:
 for z in (115,130,145,165):
  w=g.translate((195,155.8,137.55+z)).intersect(H.translate((0,y,0)))
  if w.Solids():print('contact',y,z,w.Volume(),bounds(w))
