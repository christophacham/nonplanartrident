from screen import *
c,h=pickle.load(open('check.p','rb'))
for k,m in (c|h|Hmes(0)).items():
 v=m.vertices; z=v[:,2];r=np.hypot(v[:,0],v[:,1])-.75
 deficit=r*np.tan(np.pi/9)-z
 if max(deficit)>-.5: print(k,'deficit',round(max(deficit),3),'at',v[deficit.argmax()].round(2),round(np.max((r+.75)*np.tan(np.pi/9)-z),3))
for v in [0,-.64,-3.5,-6,-8,-9.75]:
 obs=cm({i:h[i] for i in (0,1,90,100,101)})
 core=BV(tm.util.concatenate(list(Hmes(v).values())))
 print(v,[(i,gap(core,obs[i]))for i in obs],flush=True)
