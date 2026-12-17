from mesh import *
init(sys.argv[1]);ass=makecables();cables={k.split()[0]:s for k,s,_,_ in ass}
for k,l in pairs3(ass):
 b=cables[k].intersect(cables[l]);print(k,l,round(b.Volume(),5)if b.Solids()else 0,flush=True)
print(pairs(.01))
