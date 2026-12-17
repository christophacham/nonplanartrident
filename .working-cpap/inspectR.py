from reach import *
for xy in [(0,125),(-125,125),(-125,-125),(125,125)]:
 q=paths(xy,orig,496.372,39,700)
 p=fine@q; v=np.diff(p,axis=0);dl=np.linalg.norm(v,axis=1);u=v/dl[:,None];r=(dl[1:]+dl[:-1])/2/(np.linalg.norm(np.diff(u,axis=0),axis=1)+1e-8)
 print(xy,stats(q).round(2),r.argmin(),p[r.argmin()].round(2),np.round(dl.min(),2)); print(p[::40].round().astype(int).tolist())
