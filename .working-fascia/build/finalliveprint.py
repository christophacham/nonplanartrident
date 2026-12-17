from exactplate import *
from livefinal import read
from shutil import copyfile
r=dict(read('concealed base'))
def fromsource():
 for idx,name in [(2,'Left'),(3,'Right')]:
  m=r[name+' honeycomb - concealed mounts']
  save(orient(m,idx),name+' grille')
  for k,part in [('front',' end clamp x2'),('center',' center clamp')]:
   t=r[name+' 6020 clamp - '+k]
   t.apply_transform(tr.transformations.euler_matrix(0,(1 if idx==2 else -1)*math.pi/2,math.pi/2))
   save(t,name+part)
 m=r['Rear IEC - matched half hex']
 m.apply_transform(tr.transformations.euler_matrix(math.pi/2,0,np.deg2rad(42.5)))
 save(m,'Rear grille')
 cm=Path('../../outputs/R2 250/Curved front')
 for a,v in [('A right front corner','Rear left corner'),('B left front corner','Rear right corner'),('A right pad','Rear left pad - spare'),('B left pad','Rear right pad - spare')]:
  copyfile(cm/(a+'.stl'),out/(v+'.stl'))
 copyfile(cm/'H2S - black corners.3mf',out/'05 - Rear corners.3mf')
 copyfile(cm/'Voron LICENSE',out/'Voron LICENSE')
if __name__=='__main__':fromsource()
