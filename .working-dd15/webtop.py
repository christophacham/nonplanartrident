exec(open('slicetop.py').read().split('import matplotlib')[0])
for s in [1,-1]:
 a=[]
 for k in range(53,70):
  path=paths[k,s]
  t=193.567
  yy=159.97+s*13.31
  near=[(round(x,3),round(X,3),w) for x,y,X,Y,w,f in path if min(X,x)<=t<=max(X,x) and abs((y+Y)/2-yy)<.42 and 'wall' in f.lower()]
  a.append((k,len(near),near[0][2] if near else None))
 print(s,a)
