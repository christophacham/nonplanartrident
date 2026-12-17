from parts import *
from fork import solid
start('37')
# The rear arch traps the existing vertical zip-tie tab between two walls.
a=solid()
stem=box((-7,27.86,149.5),(7,47,158.0),1.6,'|Y')
seat=box((-10.4,43.55,146.2),(10.4,52.3,160.85),1.85)
clear=box((-8.31,45.64,143),(8.31,50.34,159.22),.46)
slot=box((-11,36.9,149.95),(11,39.3,153.8),.65,'|X')
relief=cyl((-58,18,166),X,14.30,39.7).rotate((0,18,0),(0,18,1),-44)
anchor=stem.fuse(seat).cut(clear).cut(slot).cut(relief)
g=a.fuse(anchor).clean()
print('seat',g.isValid(),len(g.Solids()),g.Volume())
assert len(g.Solids())==1 and g.isValid()
add('Low fork with rear tab support',g,dark,'37')

