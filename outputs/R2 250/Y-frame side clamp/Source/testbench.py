from clamp import *
from forks import hub,hubHoles
# Connected support fixture with two radial seats; matching rear beam and a 100 mm² pad.
def bar(k):
    r=105 if k==2 else 76
    d=signs[k]
    # identical test bars, two full raised lands at top and the clamped side, no contact to opposite keeper.
    g=box(15,r,-8,8,-20,-2)
    for h in [-1,1]:
        a,b=sorted([3*h,9*h])
        g=g.fuse(box(15,r,a,b,-3,0))
    a,b=sorted([7*d,10*d])
    g=g.fuse(box(15,r,a,b,-19,-13),box(15,r,a,b,-7,-1))
    return one(g)
def bench():
    anchor=one(box(-64,64,-47,-33,-30,-23).fuse(*[radial(bar(i).fuse(box(65,73,-6,6,-26,-19)),i) for i in range(2)]))
    press=one(radial(bar(2),2).fuse(box(-5,5,95,105,-3,4)))
    ls=[]
    for tx,n,h,c in [(-72,'A',hub(),'95adc4'),(72,'B',clamp(),'dd942e')]:
        for tag,body,col in [('Hub',h,c),('Load',press,'258e90'),('Fixed',anchor,'435668')]:
            ls.append((n+' '+tag,body.translate((tx,0,0)),col,'static',-1))
        for x in [press,anchor]:
            print(n,h.distance(x),overlap(x,h),flush=True)
    sg('5J Hub comparison fixtures',ls,here/'Simulation')
if __name__=='__main__':bench()
