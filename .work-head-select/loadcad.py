from parts import *
root=Path('../outputs/R2 250')
src={'h':root/'Four-wall truss arms/42 CPAP - hose and umbilical.step','f':root/'Bambu feed/43 Bambu 1 kg and PTFE.step','b':root/'Integrated CPAP/35 DownDraft - integrated CPAP.step','e':root/'41 Eco blower and PTFE.step','d':root/'Crossbow M3 option/Main/39E Crossbow - installed M3 dock.step'}
if __name__=='__main__':
 Path('cache').mkdir(exist_ok=True)
 for p,f in src.items():
  rows=[]
  for i,(n,g,c) in enumerate(read(f)):
   n=n.split('/')[-1]
   print(p,i,n,bb(g).ravel().round(2),flush=True)
   g.exportBrep(f'cache/{p}{i}.brep')
   rows.append((n,c))
  pickle.dump(rows,open(f'cache/{p}.pkl','wb'))
