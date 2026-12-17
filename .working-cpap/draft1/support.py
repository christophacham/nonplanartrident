from parts import *
from fork import solid
start('37')
# The rear arch traps the existing vertical zip-tie tab between two walls.
a=solid()
stem=box((-7,35.86,149.5),(7,47,158.0),1.6,'|Y')
seat=box((-10.4,43.55,146.2),(10.4,52.3,160.85),1.85)
clear=box((-8.31,45.64,143),(8.31,50.34,159.22),.46)
slot=box((-11,39.1,149.95),(11,41.5,153.8),.65,'|X')
g=a.fuse(stem).fuse(seat).cut(clear).cut(slot).clean()
print('seat',g.isValid(),len(g.Solids()),g.Volume())
assert len(g.Solids())==1 and g.isValid()
add('Low fork with rear tab support',g,dark,'37')
# TPU keeper in tie slot and around the existing fin's narrow third step.
