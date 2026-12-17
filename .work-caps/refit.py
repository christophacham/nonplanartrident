import os
from pathlib import Path
t=Path('tall.py').read_text().replace('PAD=18.8','PAD=16.85').replace('seat=15.5','seat=23.8\nLIP=1.8').replace('return a-END+PAD-CART,b+END-PAD-CART','return a-END+LIP+PAD-CART,b+END-LIP-PAD-CART')
t=t[:t.index('    g=stadium')] + '''    # Straight end cap, open towards +X. A recessed button fixes it to the extrusion.
    g=stadium(-4.25,4.25+LIP,-9,9,21.75,27,1.)
    g=cq.Workplane(obj=g).edges('<Z').chamfer(.7).val()
    g=g.cut(box(4.25,9,-6.25,6.25,19,28))
    return one(g.cut(post(0,0,20,28,1.7),post(0,0,20,seat,3.05)))
@lru_cache(None)
def bits():
    bolt=flip(topScrew(0,0,-seat,8.,r=1.48,cap=2.85,ht=1.65,key=2.))
    return [('Rail stop',cap(),'e87732'),('Cap M3x8 button',bolt,steel),('Cap M3 T nut',slot(3,False).translate((0,0,27)),chrom)]
''' +t[t.index('def ends(k):'):]
(Path(os.environ['CP'])/'Source'/'cap.py').write_text(t)
