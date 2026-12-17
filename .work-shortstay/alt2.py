from stay import *
def compact2():
 flange=tr.poly('YZ',[(237.5,-328),(237.5,-314),(279.,-314),(279.,-328)],-212,-205,5.8)
 # trim the existing tie saddle to the four strap slots and a radiused heel.
 cradle=extra(164).intersect(box(-270,-235,261.1,285,-330,-305))
 wing=tr.poly('XY',[(-264,257.6),(-245,251.3),(-206,250.7),(-206,265.8),(-241,265.8),(-248,266),(-264,266)],-326,-315.55,3.3)
 draft=tr.poly('XZ',[(-271,-320),(-245,-320),(-217,-326),(-202,-326),(-202,-308),(-271,-308)],-286,-225)
 wing=wing.intersect(draft)
 wing=wing.cut(box(-269,-241.,261.1,278,-316.38,-306))
 g=flange.fuse(wing,cradle).clean()
 return one(g.cut(*[t for y in (244.5,272.) for t in (ax(-218,-202,y,-321,2.68),ax(-243,-212,y,-321,5.35))]))
