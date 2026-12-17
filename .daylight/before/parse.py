import sexpdata as s,json
boards={}
for n,l in zip(["Daylight_Matchstick","Daylight","Daylight_XXL"],[158,270,370]):
 d=s.loads(open(n).read());c=[128.5,69.5] if l==158 else [13+l/2,33];r={}
 for p in d[1:]:
  if str(p[0])=="footprint":
   x,y=next(a[1:3]for a in p if isinstance(a,list) and str(a[0])=="at");k=p[1].split(":")[-1].split("_")[0];r.setdefault(k,[]).append([round(x-c[0],5),round(c[1]-y,3)])
 boards[l]=r;print(l,[(k,len(v),min(v),max(v))for k,v in r.items()])
json.dump(boards,open("pcb.json","w"))
