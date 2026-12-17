from complete import *
from scene import dumpframe,group,active
from hardaudit import overlaps
from receiver import catches
def run(which):
 path=out/which;path.mkdir(exist_ok=True)
 p=head(which)
 dump('head'+which,Group(merged(p)))
 print('dimensions',which,metric(combine(merged(p)+active())),flush=True)
 cooler=merged({'Ducts':p['Outlets'],'Bridge':p['Manifold']})
 ca=assemble('71A CPAP - arc '+which,cooler)
 a=cq.Assembly(name='71A CPAP - arc '+which+' - installed')
 add(a,ca,tool)
 printstep(a,path/'71A Installed cooling.step')
 bvhc=bvh(combine(p['Outlets']))
 g=bvh(combine(active()))
 ys=np.arange(0.,60.1,.25)
 data=[dist(g,bvhc,[0,-v,0])for v in ys]
 print(which,'air clearance',min(data),flush=True)
 gg={'A':group(active(),7000),'B':group(merged(p))}
 dumpframe('tool'+which,gg,[.48,-1,.28],[0,10,66],155,(1400,1260))
 dumpframe('lips'+which,gg,[.43,-1,-.29],[0,0,21],79,(1584,1032))
 dumpframe('jet'+which,gg,[.29,-1,.05],[0,0,24],75,(1520,1040))
 print('frames',flush=True)
 q=Group();q.attach(cooler);q.attach(p['Seat']);q.attach(catches(True))
 overlaps({'clear':q})
if __name__=='__main__':run(sys.argv[1])
