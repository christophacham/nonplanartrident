from model import *
og=S.read('31_35').translate(tuple(delta));shoe=face()
print('old plate',bounds(og),og.isValid())
print('fused',len(og.fuse(shoe).Solids()),'gap',og.distance(shoe))
print([(f.Area(),bounds(f)) for f in og.Faces() if abs(bounds(f)[2]-94.)<.01 and abs(bounds(f)[5]-94.)<.01])
print('joint area',og.intersect(shoe.translate((0,0,-.01))).Volume()/.01)
print('if exact stock rotated',og.translate((0,0,.0001)).fuse(shoe).isValid())
