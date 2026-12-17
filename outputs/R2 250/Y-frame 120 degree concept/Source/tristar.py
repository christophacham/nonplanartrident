from clamp import *
import render_fork as v
import math,csv,sys,base64,json
out=Path(os.environ['TR']);v.here=out
s3=3**.5
offset=85-120/s3
axis=[210,330,90]
centres=[(-120,-120/s3,-47),(120,-120/s3,-47),(0,100+offset,-47)]
origin120=np.array([-195,155.8-offset,-311])
def local(g):return g.translate(tuple(-origin120))
def pivot(g,i):return turn(g.translate(tuple(-np.array(centres[i]))),axis[i]-anglesOut[i]).translate(centres[i])
# Original outside ends retained. Inner ends set by the new 150 mm cuts.
rr=[170-math.hypot(120,85)+240/s3-150]*2+[140+offset-150]
q=10/s3
def shoe():
 # Symmetric 120 degree angle. Seller envelope, approximate corner web.
 def wing(S):
    r=np.array([.5,S*s3/2]);n=np.array([s3/2,-S*.5])
    def at(u,z):return tuple(np.array([q*2,0])+u*r+z*n)
    return [at(60,0),at(60,5.8),at(17,5.8),at(12,8.25)]
 a=wing(1);b=wing(-1)
 pts=[(2*q,0),*a,(2*q+13.75,0),*reversed(b)]
 g=cq.Workplane('XY',origin=(0,0,-17.5)).polyline(pts).close().extrude(15).val()
 g=edgecut(g,'|Z',lambda p:True,.7)
 g=edgecut(g,'>Z',lambda p:True,.26,True)
 g=edgecut(g,'<Z',lambda p:True,.26,True)
 g=one(g.cut(post(q*2+8,0,-20,2,2.1)))
 for S in [-1,1]:
    g=one(g.cut(turn(post(q+48,0,9,18,2.75).rotate(zero,X,90*S).translate((0,0,-10)),60*S)))
 return g
def items():
 old=list(groups('lift'))
 ext=turn(local(old[25][-1]),-anglesOut[0])
 ext=ext.translate(tuple(-bb(ext)[0]+np.array([0.,-10.,-20.])))
 ext=one(ext.intersect(box(0,150,-11,11,-21,1)))
 for k,r in enumerate(rr):
    yield ('Arm '+str(k+1)+' 2020 L150',turn(ext.translate((r,0,0)),axis[k]),'314459','arms',k)
 angpiece=shoe()
 for k,A in enumerate([150,270,30]):
    yield ('Angle '+str(k+1)+' 120 deg estimate',turn(angpiece,A),'efa32c','angles',k)
    for S in [-1,1]:
        def orient(g):return turn(g.rotate(zero,X,90*S).translate((q+48,0,-10)),A+60*S)
        yield ('M5x12 button',orient(topScrew(0,0,16.8,12)),'485f71','fasteners',k)
        yield ('Washer',orient(ring(15.8,16.8,2.65,5)),'bccada','fasteners',k)
        yield ('M5 T nut',orient(slot(5,True).translate((0,0,10))),'b1c2d0','fasteners',k)
 for i,(n,c,m,l,p) in enumerate(old):
    if i<19 or i in (25,62,99):continue
    g=local(p)
    if l=='plate':yield n,g,c,'bed',-1;continue
    if m.startswith('z'):continue
    k=0 if 26<=i<62 else 1 if 63<=i<99 else 2
    if k<2:g=pivot(g,k)
    if m.startswith('eye'):tag='eye'
    elif m.startswith('block'):tag='block'
    elif any(t in n for t in ['Stand-off','Bed screw','Bed slot nut']):tag='posts'
    elif any(t in n for t in ['Rail','rail','Cap M3']):tag='rails'
    else:tag='hardware'
    yield n,g,c,tag,k
def snap(rows):
 core=rows[:24]
 sh=[(n,one(g.intersect(box(-90,90,-65,87,-22,4))) if m=='arms'else g,c,m,k)for n,g,c,m,k in core]
 v.picture(v.resample(sh),'Junction',(.32,-.78,1.2),(0,1,0),1460,1110,'eff4f7',1.086)
def picture(rows):
 for name,hide,d,up,w,h in [('Frame',('bed','hardware','eye'),(.22,-.59,1.08),(0,1,0),1700,1220),('Under bed',(),(.38,-.52,-1),(0,1,0),1450,1190),('Plan',('bed','hardware','eye','block'),(0,0,1),(0,1,0),1320,1150)]:
    v.picture(v.resample([x for x in rows if x[3] not in hide]),name,d,up,w,h,'eff4f7',1.09)
def inspect(rows):
 bounds=[bb(g)for _,g,*_ in rows]
 print(len(rows),rr,offset)
 for i,(n,g,c,m,k)in enumerate(rows[:24]):
    a,b=bounds[i];near=[]
    for j,(nn,p,cc,mm,kk)in enumerate(rows):
        if j<=i:continue
        x,y=bounds[j]
        if (a<y+3).all()and(x<b+3).all():
            vol=overlap(g,p)
            if vol>1.e-4:print('HIT',i,j,n,nn,vol)
            d=g.distance(p)
            if d<3 and (i>2 or mm in ['arms','angles']):near.append((nn,round(d,3)))
    if i<4 or i<11:print(i,n,near,flush=True)
def mesh(rows):
 a=[]
 for n,p,f,c,m,k in v.resample(rows):
    b64=lambda x:base64.b64encode(x.tobytes()).decode()
    a.append([n,b64(p.astype('f')),b64(f.astype('uint32')),c,m,k])
 Path('star120.json').write_text(json.dumps(a,separators=(',',':')))
if __name__=='__main__':
 rows=list(items())
 for arg in sys.argv[1:]:
    if arg=='export':sg('Three 120 degree brackets - mockup',rows,out)
    else:globals()[arg](rows)
