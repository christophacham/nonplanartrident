from scan import *
import upper
pieces={}
def add(i,g,l,c,d,p,bend):
 print(i,l)
 distances(p,d,bend,tol=1,extras=pieces)
 pieces[i]=cable(p,d,bend)
def tie(*args):pass
upper.build(add,tie)
upper.blowers(add,tie)
