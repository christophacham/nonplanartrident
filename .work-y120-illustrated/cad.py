from trilift import *
import os
ws=Path(os.environ['WS']);(ws/'Views').mkdir(exist_ok=True);v.here=ws
rows=revised()
assert len(rows)==249
def take(i,dt=(0,0,0),color=None):
 n,g,c,m,k=rows[i-1];return(n,g.translate(dt),color or c,m,k)
def render(ns,tag,cam=(.45,-1,.72),up=(0,0,1),w=320,h=208,pad=1.18):
 v.picture(v.resample(ns),tag,cam,up,w,h,'f1f5f8',pad)
def ris(i,h,c=None):return take(i,(0,0,h),c)
steel='546d83';gold='e0a642';teal='07877f'
def details():
 specs={'A':45,'B':47,'C':46,'D':52,'E':[44,166],'F':169,'G':167,'H':168,'Y1':1,'Y2':4,'Y3':5,'Y4':6,'Y5':7,'R1':[50,51],'R2':53,'R3':38,'R4':39,'R5':40,'P1':32,'P2':33,'Z1':165,'Z2':171,'Z3':177,'Z4':190,'W1':25,'W2':26,'W3':30,'W4':249}
 cams={'A':(-.12,-1,.4),'C':(.96,-.32,.74),'D':(.81,-.32,-.95),'F':(-.8,1,.4),'G':(.1,-1,.42),'Y1':(-.1,-1,.74),'P1':(.67,-.36,.89),'P2':(.54,-.65,.85),'R1':(.03,-1,-.62),'Z1':(.6,-.9,.84),'Z2':(-.6,-.9,.84),'Z3':(1,-.19,.7),'W1':(1,-.34,.75),'W3':(-.58,-.98,.88),'W4':(.5,-.78,.52),'Z4':(-.5,-1,.6),'B':(.97,.17,.68),'R3':(-.5,-.95,-.8),'R4':(.45,-1,-.73)}
 for code,i in specs.items():
    ls=i if type(i)==list else [i]
    col=steel if code in ['A','B','G','H','Y4','Y5','R2','R5','P2','Z4','W2','W1'] else gold if code in ['W4','F','P1','C'] else None
    render([take(j,color=col)for j in ls],code,cams.get(code,(.45,-1,.8)))
 g=ring(0,4,1.4,2.5)
 g=g.cut(ring(1.77,2.22,2.19,2.7));g=edgecut(g,'>Z',lambda v:True,.18,True)
 render([('insert',g,gold,'bed',0)],'P3')
def large():
 # arm is horizontal along the page, with the underside facing the viewer
 rail=[]
 for i in [1,31,32,33,*range(34,44),*range(50,61)]:
    n,g,c,m,k=take(i)
    z=0
    if i==31:z=6
    if i==32:z=11
    if i==33:z=23
    if 34<=i<=37 or i in [40,43]:z=-5;c='778da0'
    if i in (38,41):z=-16
    if i in (39,42):z=-26
    if i in (50,51):z=-16
    if i==52:z=-27
    if 53<=i<=56:z=-39
    if 57<=i<=60:z=-26
    if i==1:c='324c60'
    p=turn(local(g),-30).translate((0,0,z))
    rail.append((n,p,c,m,k))
 render(rail,'railexp',(.09,-1,-.28),(0,0,1),1480,1020,1.09)
 rear=[take(i)for i in (3,25,26,27,28,29,30,104,105,106,107,91,92,93)]
 render(rear,'wire',(-1,.07,.78),(0,0,1),1460,820,1.07)
 render([take(i) for i in (177,249,190,202,226,247)],'rearfork',(-1,.32,-.74),(0,0,1),1430,797,1.09)
 render([take(i)for i in (1,2,3,4,5,6,7,8,9,10,11,12,13,14,15,16,17,18,19,20,21,22,23,24,32,33,62,63,92,93)],'armset',(.2,-.57,1.2),(0,1,0),1400,1030,1.08)
 j=[]
 for i in [4,5,6,7,8,9,10]:
    n,g,c,m,k=take(i)
    if i!=4:
       d=1 if i<8 else -1
       tx={5:26,6:10,7:-10,8:26,9:10,10:-10}[i]
       t=math.radians(150+60*d)
       g=g.translate((tx*d*math.sin(t),-tx*d*math.cos(t),0))
       if i in [6,9]:c='7a94ab'
    j.append((n,turn(local(g),-60),c,m,k))
 render(j,'angleexp',(0,-.29,1),(0,1,0),1580,914,1.13)
if __name__=='__main__':(details if 'detail'in sys.argv else large)()
