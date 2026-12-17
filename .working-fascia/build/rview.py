import sys
r=open('renderside.py').read()
r=r[:r.index('for i,(look,cen')]+'''for i,(look,cen,scale,wh) in enumerate([((.28,1,.22),(-33,387,-550),48,(805,525)),((-.36,1,.12),(-355,385,-551),46,(732,508)),((.03,1,.03),(-195,390,-551),54,(1380,344))]):
'''+r[r.index(' cam=ren.GetActiveCamera()'):]
r=r.replace('for a in options:show(a,(.97,.16,.13),.22)','for a in options:show(a,(.97,.016,.013) if "pad" in a else (.23,.245,.26),.22)')
exec(r)
