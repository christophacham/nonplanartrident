from stay import *
def compact2():
 flange=tr.poly('YZ',[(237.5,-328),(237.5,-314),(279.,-314),(279.,-328)],-212,-205,5.8)
 # Common foot on the print surface; rounded heel and swept return into the tie cradle.
 a=extra(164).intersect(box(-270,-235,260.,285,-330,-305))
 wing=tr.poly('XY',[(-264,259),(-251,254),(-240,251.3),(-206,250.6),(-206,265.8),(-238,265.8),(-245,273),(-264,273)],-325,-316.5,3.5)
 # full thickness 5.5 at mount and even 4.75 at the small end
 draft=tr.poly('XZ',[(-271,-320),(-244,-320),(-213,-326),(-202,-326),(-202,-308),(-271,-308)],-286,-225)
 wing=wing.intersect(draft)
 g=flange.fuse(wing,a).clean()
 return one(g.cut(*[t for y in (244.5,272.) for t in (ax(-218,-202,y,-321,2.68),ax(-243,-212,y,-321,5.35))]))
