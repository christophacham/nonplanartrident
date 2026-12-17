from inspect_step import *
# Keep original occurrences and their transforms. The chassis has frame hardware,
# the Z motors, stops and vertical rails. Only add the bed-specific branches.
allow={2547916:{7484,7487},2548162:{7443,7444,7445,7446,7447,7448,7449,7454},2548441:{7350}}
exclude={n for n,(u,v) in edges.items() if u in allow and n not in allow[u]}
roots={2547916}
code=(Path('outputs/R2 250/Source/core.py')).read_text()
exec(code[code.index('nodes=set'):code.index('ren={')])
ren={b'Trident_Assembly':b'20A Stock R2 bed',b'Frame':b'20A Full length bed frame',b'Z Assembly':b'20A Stock bed and Z carriages'}
exec(code[code.index('def pretty'):].replace("Path(__file__).resolve().parents[1]/'10 R2 chassis.step'","Path('.work-bed-select/20A Stock R2 bed.step')"))
