from parts import *
import sys
sys.path.insert(0,str(out/'Source'))
import twin as t
from verify import mesh
import trimesh as tm
def make_duct():
 # Use the original inlet and fan bay. Keep the 12 flow channels and give the full-length front rail a continuous clear path.
 source=(out/'Source/twin.py').read_text()
 source=source[:source.index('if __name__')].replace('PORT=113.4','PORT=93.4').replace('(116,263),(116,TOP)','(96,263),(96,TOP)').replace('p=p.cut(*[v.translate((0,0,t)) for t in [-9,0,9]])','pass').replace('y=56.-i*8.2','y=42.-i*8.2')
 exec(source,t.__dict__)
 base=t.build()
 stock=cq.importers.importStep(str(out/'Nonplanar ducts/12032 pair - installed.step')).val().Solids()[0].translate((390,-181,500))
 logo=t.box(30,32,-21,21,211,262).cut(stock)
 print('logo',[(v.Volume(),bb(v).round(2)) for v in logo.Solids()])
 res=base.cut(logo).clean()
 return t.one(res)
if __name__=='__main__':
 g=make_duct()
 print('nominal',bb(g),g.isValid(),g.Volume())
 both=[]
 a=cq.Assembly(name='40B R2 clearance ducts')
 for side in (0,1):
  h=t.installed(g,side).translate((-390,0,-500))
  a.add(h,name=['Left','Right'][side]+' R2 clearance duct',color=cq.Color(.196,.196,.196));both.append(h)
 a.export('revised/40B R2 clearance ducts.step',write_pcurves=False)
 p=g.rotate((0,0,0),(0,1,0),-90).translate((294.5,96,9))
 p.exportStep('revised/40B Duct - print two.step')
 p.exportStl('revised/40B Duct - print two.stl',.01,.07,relative=False)
 m=tm.load('revised/40B Duct - print two.stl')
 print('print',m.is_volume,m.body_count,m.extents)
