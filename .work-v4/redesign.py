from pathlib import Path
import os
src=Path(os.environ['OUT'])/'Source'
s=Path('init.py').read_text()
s=s.replace('    boss=ax(30.55','''    for a in (23.7,52.3):
        for sign in (-1,1):
            lo,hi=sorted((11*sign,21*sign))
            base=one(base.fuse(bevel(stadium(a,a+9.,lo,hi,face-5,face,1.5),.3)))
    boss=ax(30.55''')
s=s.replace('    return g,mounts','''    for x in (-15.,81.):
        for sign in [-1,1]:
            lo,hi=sorted((11*sign,22*sign))
            g=one(g.fuse(stadium(x-4.5,x+4.5,lo,hi,DECK,DECK+6,2.)))
    return g,mounts''').replace('(-15.,80.)','(-15.,81.)').replace('[-15.,80.]','[-15.,81.]').replace('(-11,11)','(-18,18)').replace('[-11,11]','[-18,18]')
s=s.replace('Travel bumper 3x6x14','Travel bumper 3x6x12').replace('DECK-14.','DECK-12.').replace('Stop M3x18','Stop M3x16').replace('DECK-12.,18','DECK-12.,16')
s=s.replace('def adapter(k):','@lru_cache(None)\ndef adapter(k):').replace('def root4(k):','@lru_cache(None)\ndef root4(k):')
(src/'v4.py').write_text(s)
p=src/'verify.py';s=p.read_text().replace('77-CART-slide[k]-18.8','78-CART-slide[k]-18.8')
p.write_text(s)
