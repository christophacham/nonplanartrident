from repos import *
from cut import *
for n,z in [('L1',47.35),('L31',94.58),('L24',47.342),('L57',47.34),('T54',7.035),('T5',-4.99),('Ps0',41.29),('Ace3',0)]:
 g=rd(n)
 if n=='Ace3':continue
 m=mm(g,.02,.13)
 print(n,z,[v.round(5).tolist() for v in sections(m,z)][:9],flush=True)
