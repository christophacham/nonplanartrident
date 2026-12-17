import sys
r=open('renderside.py').read()
r=r[:r.index('for i,(look,cen')]+'''for i,(look,cen,scale,wh) in enumerate([((1,-.26,.22),(4,195,-552),47,(1240,488)),((1,0,0),(4,157.875,-551.92),37,(810,540)),((-.93,-.19,.46),(-6,197,-551),54,(960,478))]):
'''+r[r.index(' cam=ren.GetActiveCamera()'):]
exec(r)
