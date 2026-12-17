from seal import *
def check(s,n):
 v=s.Shells()
 print(n,len(v),s.isValid(),[(round(cq.Solid.makeSolid(h).Volume(),2)) for h in v],flush=True)
 assert s.isValid() and len(v)==2
g=read('PRight - hollow fan cassette')
check(g.fuse(cyl((28.83,-9.75,44.65),X,6.7,.86),box((19.4,-24,24.8),(30,7,25.24))),'cassette')
check(capfork(read('PLow fork with rear tab support')),'fork')
check(capriser(read('PRight - swept riser')),'riser')
