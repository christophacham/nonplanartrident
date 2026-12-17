from contact import *
from service import cp,P
def main():
 g=stored('service')
 print('Service',[(n,len(m.faces),m.bounds.flatten().round(3).tolist())for n,c,m in g])
 st=pickle.load(open(cp/'frame.pkl','rb'))
 allh=cm([(k,'',m)for k,m in st.items() if len(m.faces)>0])
 for n,c,m in g:
  hit,hits=allh.in_collision_single(m,return_names=True)
  if hit:print('intersection',n,hits)
  else: print('Dmin',n,allh.min_distance_single(m,return_name=True))
 del allh,st
 live=stored('live')
 h=tm.load(work.parent/'.alps-integration/ch.stl')
 for n,items,offset in [('Carriage',[('saddle','',h)],P),('Tethers',live,BASE),('Bar',stored('moving'),(-195,64,Z+198)),('Guide',stored('frame'),BASE)]:
  print(n,flush=True);report(g,shift(items,offset))
 hpath=work.parent/'.alps-integration/head.pkl'
 if hpath.exists(): print('new head');report(g,shift(pickle.load(open(hpath,'rb')),P))
if __name__=='__main__':main()
