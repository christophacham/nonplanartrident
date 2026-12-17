from lower import *
t=biarc(h[-1]);print('arc delta',sum(e.Length() for e in t)-h[-1].Length())
for i in [0,1]:print(t[i].startPoint(),t[i].endPoint(),t[i].tangentAt(0),t[i].tangentAt(1))
