"""All dimensions in mm. Local Z=0 is the top face of the three profiles."""
from stay import *
from forks import ang,anglesOut,slot,hub,hubHoles,sg,ring,overlap
from functools import lru_cache
here=Path(os.environ['HC'])
zeroPt=(-195.,155.8,-311.)
endR=[61.5,61.5,45.5]
screwR=[38.,38.,33.]
signs=[-1,1,-1]
def radial(x,k):return turn(x,anglesOut[k])
def placed(x):return x.translate(zeroPt)
def edgecut(g,axis,cond,r,ch=False):
 w=cq.Workplane(obj=g);es=[e for e in w.edges(axis).vals() if cond(e.Center())]
 if not es:return g
 w=w.newObject(es);return one((w.chamfer(r) if ch else w.fillet(r)).val())
@lru_cache(None)
def clamp():
    # Mill three open channels in the underside, with one datum and one relieved side each.
    disk=post(0,0,-17,6,29.)
    g=disk
    for k,r in enumerate(endR):
        wing=stadium(0,r,-16,16,-17,6,4)
        g=one(g.fuse(radial(wing,k)))
    g=edgecut(g,'|Z',lambda v:abs(np.hypot(v.x,v.y)-29)<.05,6.0)
    # Rounded landing supports the entire rear washer without crowding the wire holder.
    g=one(g.fuse(post(0.,41.,0,6,7.75))).clean()
    g=edgecut(g,"|Z",lambda v:abs(v.y-45.5)<.001 and abs(v.x)<9,4.0)
    # Relieve intersections in the middle, round vertical edges of underside channels.
    tool=post(0,0,-21,0,15.8)
    for k,d in enumerate(signs):
        a,b=sorted([10*d,-10.35*d])
        tool=one(tool.fuse(radial(box(0,70,a,b,-22,0),k)))
    tool=edgecut(tool,'|Z',lambda v:abs(np.hypot(v.x,v.y)-15.8)<.05,2.5)
    g=one(g.cut(tool))
    g=edgecut(g,'>Z',lambda v:True,.85,True)
    g=edgecut(g,'<Z',lambda v:True,.65,True)
    cuts=[post(0,0,-20,8,6)]
    for k,xy in enumerate(hubHoles):
        for x in xy:cuts.append(radial(post(x,0,-1,7,2.75),k))
        # one hole per arm
        cuts.append(radial(turn(ax(8,19,-screwR[k]*signs[k],-10,2.75),90*signs[k]),k))
    return one(g.cut(*cuts))
def side(k):
    x=screwR[k];d=signs[k]
    st=slot(5,True).rotate(zero,X,-90*d).translate((x,10*d,-10))
    # orient top screw and washer like the six upper connections.
    g=topScrew(0,0,17.,12.).rotate(zero,X,-90*d).translate((x,0,-10))
    w=ring(16,17,2.66,5).rotate(zero,X,-90*d).translate((x,0,-10))
    return [(n,placed(radial(z,k)),c)for n,z,c in [('Side nut M5',st,'abbcc9'),('Side washer 1 mm',w,'c0ccd1'),('Side M5x12',g,'526778')]]
def fits():
 l=list(groups('lift'))+list(groups('housing'))
 test=[('Clamp',placed(clamp()),'d99839')]+[item for k in range(3)for item in side(k)]
 group=[(n,s)for n,c,m,x,s in l[1:]]
 for n,g,c in test:
    print(n,bb(g).round(2).ravel(),flush=True)
    for name,p in group:
        a,b=bb(p);x,y=bb(g)
        if (a<y+1.1).all() and (x<b+1.1).all():
            vol=overlap(g,p)
            if vol>1e-4:print('HIT',name,vol,flush=True)
            elif n=='Clamp' and not ('Hub' in name or 'M5x12' in name or 'washer' in name):print(' Gap',name,round(g.distance(p),4),flush=True)
    group.append((n,g))
if __name__=='__main__':
 print('clamp',clamp().isValid(),clamp().Volume(),bb(clamp()),flush=True)
 cq.exporters.export(clamp(),str(here/'Parts'/'Hub.step'))
 fits()
def join():
 return [('Hub - three side clamps','dea243','bed','structure',placed(clamp()))]+[(('FL','FR','Rear')[k]+' '+n,c,'bed','structure',g) for k in range(3)for n,g,c in side(k)]
def module():
 return join()+list(groups('lift'))[1:19]+[('2020 arm '+str(i),'394b64','bed','structure',geom('lift',i))for i in (25,62,99)]
