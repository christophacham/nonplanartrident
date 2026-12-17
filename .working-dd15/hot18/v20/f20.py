from repos import *
targets={'X.step':('Phaetus/Rapido-X','Rapido X.STEP'),'G.step':('VzBoT3D/Goliath','CAD/Goliath Mockup AIR.STEP'),'models.zip':('VzBoT3D/Goliath','CAD/Goliath models.zip'),'P.zip':('Phaetus/Rapido','Product Model/Rapido models HF.zip')}
def one(t):
 try:f(*targets[t],t)
 except Exception as e:print(t,e)
with ThreadPoolExecutor(5) as T:list(T.map(one,targets))
