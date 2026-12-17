"""Trident 250. Local fork pin centre at (0,0,0), positive X toward the hub. mm."""
from structure import *
import structure as previous
here=Path(__file__).resolve().parent.parent
results=here/'Analysis'
out=here/'CAD'
def round_pts(w,params,orient):
    for radius,sub in params:
        ee=[e for e in w.edges('|'+orient).vals() if any((e.Center().x-a)**2+((e.Center().y if orient=='Z' else e.Center().z)-b)**2<1.e-6 for a,b in sub)]
        assert len(ee)==len(sub),(radius,len(ee),sub)
        w=w.newObject(ee).fillet(radius)
    return w.val()
def baseZ(rear):return -18 if rear else -13
def planform(rear):
    # The first mounting surfaces and bolt lines remain on the stock datums.
    q=tr.shapeplan(rear,1.55)
    if rear:
        pts=[(x-20,y)for x,y in q[:6]]+[(-53,19.8),(-9,13),(12,13),(12,-13),(-9,-13),(-54,-20),(-84,-22.85),(-108,-35.1),(-144.05,-35.1)]
        pts[2]=(-119.3,-11.2);pts[3]=(-119.3,11.4)
        ends=[(1.6,[pts[0],pts[1],pts[-1]]),(4,[pts[2],pts[3],pts[4],pts[-2]]),(17,[pts[5],pts[-3]]),(22,[pts[6],pts[-4]]),(26,[pts[7],pts[-5]])]
    else:
        pts=q[:4]+[(-40,20.2),(-9,13),(12,13),(12,-13),(-9,-13),(-41,-20.7),q[-1]]
        pts[2]=(-119.3,-11.2);pts[3]=(-119.3,11.4)
        ends=[(1.6,[pts[0],pts[1],pts[-1]]),(6,[pts[2],pts[3]]),(19,[pts[4],pts[-2]]),(20,[pts[5],pts[-3]])]
    w=cq.Workplane('XY',origin=(0,0,baseZ(rear))).polyline(pts).close().extrude(55)
    p=round_pts(w,ends,'Z')
    return one(p.intersect(box(-135,15,-60,60,baseZ(rear),43))) if rear else one(p)
def tangent(p,r,sgn):
    x,z=p;D=x*x+z*z;d=sgn*r*math.sqrt(D-r*r)/D
    return (x*r*r/D+d*z,z*r*r/D-d*x)
def profile(rear):
    tip=8.25
    if rear:
        top=[(-150,31.6),(-71,31.6),(-52,4.3),(-30,4.05)]
        rounds=[(15,[top[1]]),(9,[top[2]]),(46,[top[3]])]
    else:
        top=[(-150,29.94),(-55,29.94),(-35.5,6.35)]
        rounds=[(15,[top[1]]),(9,[top[2]])]
    under=(-23 if rear else -18,baseZ(rear))
    w=cq.Workplane('XZ',origin=(0,52,0)).polyline(top+[tangent(top[-1],tip,1)]).threePointArc((tip,0),tangent(under,tip,-1)).lineTo(*under).lineTo(-150,baseZ(rear)).close().extrude(104)
    return one(round_pts(w,rounds+[(13,[under])],'Y'))
def skin(k,rad=1.25):
    g=one(planform(k==2).intersect(profile(k==2)))
    if rad:
        ed=[e for e in g.Edges() if e.geomType()=='CIRCLE' and abs(e.radius()-8.25)<0.01 and abs(abs(e.Center().y)-13)<1.e-4]
        assert len(ed)==2,len(ed)
        g=one(cq.Workplane(obj=g).newObject(ed).fillet(rad).val())
    return g
@lru_cache(None)
def formed(k):
    if k==1:return one(formed(0).mirror('XZ'))
    g=skin(k)
    slot=cq.Workplane('XY',origin=(0,0,-20)).moveTo(-11.3,-6.5).lineTo(15,-6.5).lineTo(15,6.5).lineTo(-11.3,6.5).close().extrude(40).edges('|Z and <X').fillet(2.65).val()
    g=one(g.cut(slot))
    pinbore=turn(ax(-25,25,0,0,3.12))
    g=one(g.cut(pinbore))
    ed=[e for e in g.Edges() if e.geomType()=='CIRCLE' and abs(e.radius()-3.12)<.001]
    g=one(cq.Workplane(obj=g).newObject(ed).chamfer(.32).val())
    tools=[cut.translate((-20 if k==2 else 0,0,18)) for cut in tr.hardware(k==2)]
    if k==2:tools.append(post(-102.2,0,-30,-13,12.2))
    return one(g.cut(*tools))
def replace_station(row,k):
    n,g,c,m=previous.replace_station(row,k)
    return n,formed(k) if n=='Z fork' else g,c,m
@lru_cache(None)
def revised():
    return [(n,put(formed(k),k) if n.endswith('Z fork') else g,c,m,k)for n,g,c,m,k in previous.revised()]
if __name__=='__main__':
    for k in [2]:
        try:
            g=formed(k);print(k,'vol',round(g.Volume(),2),bounds(g),'valid',g.isValid(),flush=True)
            name=['frontRev','rightRev','rearDeep'][k]
            cq.exporters.export(g,str(results/(name+'.step')))
        except Exception:
            import traceback;traceback.print_exc()
