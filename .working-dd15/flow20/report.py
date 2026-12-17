from footprint import *
def report(n):
 ts=sorted(int(f.name) for f in Path(n).glob('[1-9]*') if (f/'phi').exists())
 if not ts:return
 c=Case(n,ts[-1]);ring=c.ring()
 z=ring.mean()
 prev=Case(n,ts[-2]).ring() if len(ts)>1 else np.zeros(8)
 print('%2s %3d | %.2f %+.2f%% | min %.2f %-2s | F %.2f | max %.2f | flow %.2f | err %.3g%% | dSector %.2f'%(n,c.t,z,100*(prev.mean()/z-1),ring.min(),'R BR B BL L FL F FR'.split()[ring.argmin()],ring[6],ring.max(),sum(c.q),abs(c.error)*100,np.max(abs(ring-prev))))
if __name__=='__main__':
 for n in sys.argv[1:]:report(n)
