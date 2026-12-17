from pathlib import Path
import numpy as np,sys
src=Path('../.feed43/snap')
exec((src/'build.py').read_text().split('def makefeed')[0])
root=src
sys.path.insert(0,'../.working-cpap')
import route as r
ca=r.paths()[1]
print('arc',r.cx,r.cy,r.r,[(e.Length(),e.startPoint().toTuple()) for e in ca])
# Guide the PTFE above the existing cable through the broad turn
def P(a):return np.array([-279-r.r*sin(a),r.cy-r.r*cos(a),-43.409])
def ed(v):
 a=P(0);k=P(pi);t=pi*.82
 first=bez([B,B+Z*32,[-219,154,-20],[-245,209-v,-36],a+X*28,a])
 last=bez([P(t),P(t)+np.array([-cos(t),sin(t),0])*40,[-264,353,-56],[-214,337,-80],A+V*32,A])
 return [first,r.arc(P(0),P(t/2),P(t)),last]
def dist(q):
 x=np.array([e.positionAt(i/200).toTuple() for e in q for i in range(201)])
 return sum(e.Length()for e in q), x.min(0),x.max(0)
if __name__=='__main__':print(dist(ed(0)))
