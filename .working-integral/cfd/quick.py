from summary import *
import sys
for k in sys.argv[1:]:
 try:
  r,u=case(k,show=False)
  print(k,r['t'],'dP',round(r['dp']),'mean %.2f front %.2f rear %.2f min %.2f'%(r['ring'],r['sectors'][6],r['sectors'][2],min(r['sectors'])),flush=True)
 except Exception as e:print(e)
