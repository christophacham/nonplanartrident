from screen import *
import importlib
sys.path.extend([str(root/'.alps-mech'),str(root/'.alps-lift')])
import cartridge as al
def pcb(y,z=50,x=0):
 return [(n,co,b.translate((x,y+14.65,z-84.9))) for n,co,b in al.board().cad]
if __name__=='__main__':
 a=pcb(0,0)
 c,h=pickle.load(open('check.p','rb'))
 m=BV(tm.util.concatenate([mesh(b) for n,co,b in a]));o=cm(c|{k:v for k,v in h.items()if k!=4}|Hmes(-8.6))
 for y,z in [(19.35,52),(19.55,49),(19.95,44),(20,52),(19.6,54),(19.85,51),(18.8,55),(19.86,32),(19.85,28)]:
  m.setTranslation(np.array([0.,y,z])); print(y,z,[(i,g)for i,v in o.items() if (g:=gap(m,v))<.5],flush=True)
