from inspection import *
name=sys.argv[1];rows=grouped(Path(name+'.step'))
for j,(n,v,c) in enumerate(rows):
 b=bounds(v);label=n.split('/')[-1]
 print(j,label[:56],b.round(3),'size',(b[3:]-b[:3]).round(3),flush=True)
 if name=='sherpa' or name=='chimera' and j<600 or name=='cx' and j<400:
  v.exportBrep(name+str(j)+'.brep')
