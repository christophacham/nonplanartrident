from camcompare import *
ray.out=out.parent/'70 Rear C - Radxa'
ray.out.mkdir(exist_ok=True)
setkit(True)
cc[2]=newC
ray.names[:6]=['Left rail','Right rail','Rear crossrail','Front rail','Left upright','Right upright']
for a,b in zip(keys,cc):cams[a]=b
montage([125,125],'Internal views    /    Rear crossrail revision','Installed views.jpg')
