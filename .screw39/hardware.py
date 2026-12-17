from scene39 import *
from PIL import Image,ImageDraw,ImageFont
import vtk
from vtk.util.numpy_support import numpy_to_vtk,numpy_to_vtkIdTypeArray,vtk_to_numpy
dest=out
exec('def view('+ (here.parent/'.working-dock/render.py').read_text().split('def view(')[1].split('def plate(')[0].replace('p.SetAmbient(.31)','p.SetAmbient(.28)'))
def norm(a):
 m=mesh(a,.01)
 if hasattr(tm.graph,'smooth_shade'):return tm.graph.smooth_shade(m,angle=.58)
 return m
def vf(items,eye,center,height,dim):
 return view({(str(j),c):norm(m) for j,(n,m,c) in enumerate(items)},eye,np.array(center),height,dim,2)
ff,mm,dd=bodies()
def assembly(h):return ff+[(n,m.translate(tuple(slide(h))),c)for n,m,c in mm]+[(n,m,c)for _,n,m,c in springpieces(h)]
def font(sz,b='SemiBold'):return ImageFont.truetype('/usr/share/fonts/TTF/OpenSans-'+b+'.ttf',sz)
# Layout aligned with each fastener's insertion direction
f={n:g for n,g,c in ff};m={n:g for n,g,c in mm}
p1=[('screw',m['guide 1'].translate((0,-16,0)),'536577'),('bush',m['Printed guide bush 1'].translate((0,-9,0)),'C92032'),('insert',m['M3 track insert 1'].translate((0,12,0)),'C8923F')]
p1.append(('guide',f['station'].intersect(box((7.,3.9,96.7),(15.,9.6,105.3))),'3C4B59'))
p1.append(('seat',m['shuttle'].intersect(box((7.,9.5,96.5),(15.,14.8,105.1))).translate((0,12,0)),'C12837'))
p2=[('screw',f['spring stud'].translate((0,24,0)),'536577'),('inner',f['Printed top collar 1'].translate((0,3,0)),'85929D'),('outer',f['Printed top collar 2'].translate((0,11,0)),'85929D'),('hook',springpieces(0)[0][2].translate((0,7,0)),'B38B54'),('insert',f['fixed spring insert M3'],'C8923F'),('seat',post().intersect(box((28.5,7,132.2),(37.5,19,141.2))),gph)]
sheet=Image.new('RGB',(1710,944),'#f7f9fb')
d=ImageDraw.Draw(sheet)
def label(x,y,s,sz=22,color='#193344',weight='SemiBold'):d.text((x,y),s,fill=color,font=font(sz,weight))
label(31,20,'TRIDENT    /    39C     •     M3 SCREW ALTERNATIVE',20,'#456378','Bold');label(29,67,'One screw size for the guides, spring anchors and frame',42)
for j,(v,eye,pt,ht,lab,text,sub) in enumerate([(p1,[-1,-.38,.32],[11,4.7,101],25,'Guide screw   × 2','M3 × 12   /   Flanged bushing   /   Guide   /   Slide','The flange sits under the head. The 6 mm barrel\npasses through the slot and seats against the insert.'),(p2,[1,.36,.28],[33,28,136.7],24.8,'Spring anchor   × 2','M3 × 12   /   Collar   /   Spring eye   /   Collar','Place both narrow lips inside the eye. They meet\nin the middle so the eye can pivot freely.')]):
 x=30+j*834;sheet.paste(vf(v,eye,pt,ht,(814,447)),(x,154))
 label(x,622,lab,30);label(x,682,text,25,'#00756B');d.multiline_text((x,746),sub,font=font(25,'Regular'),fill='#395466',spacing=11)
d.line((30,861,1679,861),fill='#c4cfd6',width=2)
label(30,885,'Exploded sections. Both joints use the same M3 × 5 mm OD × 4 mm heat set. The top-down lever contact uses the single M3 × 20 screw.',22)
sheet.save(dest/'Guide and spring.png');sheet.thumbnail((1040,680));sheet.save(here/'joints.png')
