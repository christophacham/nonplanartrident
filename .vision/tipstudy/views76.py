from wirecheck76 import *
from solid76 import out,D,tip,P
from show74 import show,cols,Image,ImageDraw,ImageFont
import show74 as sh
import shutil
shutil.copy('v76/prototypes.jpg',out/'Three trials.jpg')
red,extra=pickle.load(open('v76/C.pkl','rb'))
rec=pickle.load(open('v76/kit.pkl','rb'))
obj={k:tm.Trimesh(v,f,process=False)for k,v,f,c in rec}
p,r=profile();route,_=fil(p,r)
wire=jacket(route-n.datum)
cols.update({k:c for k,v,f,c in rec})
cols.update({'Red faceplate':'df3020','NC76':'04b9be','EZON Optical glass':'086b80'})
body=obj|{'Red faceplate':red,'NC76':wire}
sh.assembly=body;sh.fixed.pop('32_0',None)
def separated():
 return {k:m.copy().apply_translation(-D*15) if k.startswith('EZON')else m for k,m in body.items()if not k.startswith(('Flex','Lead','NC76'))}
exec(Path('previewrender.py').read_text().split('geom()')[1].split('def page():')[0])
installed=sh.installed
def sheet():
 geocache()
 im=Image.new('RGB',(2020,1530),'#fafaf9');pen=ImageDraw.Draw(im)
 txt(pen,40,22,'DownDraft   /   One-piece camera cover',49,True)
 txt(pen,1970,37,'76     /     INTEGRAL SNAP FIT',25,True,'#b53523','ra')
 panels=[('Front    /    CPAP','Original cover screws. No additional clamp or camera screws.',(installed(),[26,-158,-35],[0,-16,17],84)),('Underside    /    Dual 4010','The two flexible fingers are part of the red cover.',(installed('D'),[29,89,-137],[0,-15,12.2],45)),('Camera insertion    /    Cover removed','Lay in the lead. Slide the board into the seat until the hooks engage.',(separated(),[75,104,-62],[1,-15,10],43)),('Lens view    /    Simulated centre crop','The centre ray hits the plate 1 mm in front of the nozzle.',None)]
 for i,(title,caption,tup) in enumerate(panels):
  x=40+i%2*990;y=113+680*(i//2)
  txt(pen,x,y,title,30,True)
  shot=detail(*tup,950,548,8)if tup else pov(1520,877).resize((950,548),Image.Resampling.LANCZOS)
  im.paste(shot,(x,y+52));txt(pen,x,y+610,caption,23)
 txt(pen,40,1470,'5 mm EZON    /    35.5° downward aim    /    0.2 mm simulated layer gap    /    Check lens dimensions, close focus and snap retention on a sample.',22)
 im.save(out/'Installed.jpg',quality=96,subsampling=0);im.thumbnail((1000,800));im.save('v76/final.jpg')
def wiring():
 im=Image.new('RGB',(2000,1050),'#fafaf9');pen=ImageDraw.Draw(im)
 txt(pen,40,20,'NC76   /   Dedicated camera lead',47,True)
 txt(pen,42,92,'Centred routing study     •     Teal shows the camera cable. Selected parts are hidden for visibility.',24)
 up=pickle.load(open('v76/upper.pkl','rb'))
 meshes={k:m.copy().apply_translation(-n.datum)for k,m in up.items()if k in ('h1','h6','h7','h8','h9')}
 for k in meshes:cols[k]='353c49'
 for k in list(fixed):
  if k.startswith('35_'):cols[k]='788b94'
 a=body|{k:v for k,v in fixed.items()if k.startswith('35_')or k in ['31_55','31_54','31_0','31_1']}
 sub=[(body,[75,98,69],[0,-19,16],40,'01    Wire channel','Lay in the lead from the open side.'),(a,[188,50,11],[0,15,76],133,'02    Along the toolhead','Keep the USB lead separate from CAN.'),(meshes|{'NC76':wire},[78,-89,156],[-78,148,139],332,'03    Rear handoff','Continue to the external USB interface.')]
 for i,(m,off,t,w,h,c)in enumerate(sub):
  x=38+i*650
  txt(pen,x,161,h,26,True)
  im.paste(detail(m,off,t,w,625,702,5),(x,215))
  txt(pen,x,933,c,22)
 txt(pen,40,995,'637 mm nominal route to rear handoff   /   1.6 mm cable envelope   /   Add termination and service allowances before cutting.',22)
 im.save(out/'Cable.jpg',quality=95);im.thumbnail((1100,725));im.save('v76/wire.jpg')
if __name__=='__main__':sheet();wiring()
