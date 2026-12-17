from service import *
from rack import lines,BASE
from contact import stored,shift
from render import group,glb
a=cq.Assembly(name='Live pose services')
a.add(aset('Ten tool services',lines(True,153.251)),loc=cq.Location(cq.Vector(*BASE)))
a.add(aset('Main supply and drive loom',service()))
export(a,'Live - Tool lines and CPAP')
glb({'Tool tethers':group(shift(stored('live'),BASE)), 'Main CPAP and loom':group(stored('service'))},out/'Live - Tool lines and CPAP.glb')
