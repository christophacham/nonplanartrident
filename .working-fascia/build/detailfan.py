r=open('renderside.py').read()
r=r[:r.index('for i,(look,cen')]+'''for i,(look,cen,scale,wh) in enumerate([((-.63,-.35,.75),(-9,158,-530),21,(870,510)),((-.67,-.31,.83),(-8,198,-550),51,(1150,583)),((-.92,-.25,.60),(-8,195,-551),61,(1150,440))]):
'''+r[r.index(' cam=ren.GetActiveCamera()'):]
exec(r)
