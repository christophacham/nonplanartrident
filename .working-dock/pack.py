from screen import *
def cad():
 a=cq.Assembly(name='Trident - passive cutter dock')
 col=lambda c:cq.Color(*[i/255 for i in bytes.fromhex(c)])
 for i,g in enumerate(d):
  a.add(g,name=['Upright bracket','Contact pad 1.5','Lower M5 reference','Upper M5 reference'][i],color=col(['374652','35cbb1','a6adb4','a6adb4'][i]))
 for i,g in enumerate(s):
  a.add(g.translate(tuple(pos())),name=['Lever shoe lower','Lever shoe upper','Outer M2.5 reference','Outer nut reference','Inner M2.5 reference','Inner nut reference'][i],color=col('ff8b29' if i<2 else '77828f'))
 f=outdir/'Passive cutter dock - first contact.step';a.export(str(f),write_pcurves=True)
 items=cq.importers.importStep(str(f)).val().Solids()
 print('STEP',len(items),[round(x.Volume(),1) for x in items]);assert len(items)==10 and all(x.isValid() for x in items)
 for i,g in enumerate(d[:2]+s[:2]):
  print(i,len(g.Solids()),g.isValid(),round(g.Volume(),1))
if __name__=='__main__':cad()
