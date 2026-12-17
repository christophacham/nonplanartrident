from popt import *
import popt
from PIL import Image,ImageDraw
from pathlib import Path
src=Path('ray.py').read_text().split('def render(')[1].split('def montage(')[0]
def movebed(dz=0,cpap=True,show=False,q=[125,125]):
 bed(-213.4+dz)
 configure(cpap,dz,show)
 ray.init(np.array(q));ray.scene.pop('moving')
 exec('def render('+src.replace('213.4',str(213.4-dz)),vars(ray))
def shot(c,w=832,h=468,ss=1.25):
 return ray.render(c,round(w*ss),round(h*ss)).resize((w,h),Image.Resampling.LANCZOS)
def put(d,x,y,t,size=27,b=False,c=None,anchor=None):
 d.text((x,y),t,font=font(size,'Bold' if b else 'SemiBold'),fill=c or ('#112f42' if b else '#445d6a'),anchor=anchor)
def save(im,n,small):
 im.save(out/n,quality=96,subsampling=0);im.thumbnail((1060,1000));im.save(small+'.jpg',quality=95)
def layout():
 movebed(0,True,True,[0,25])
 candidates=[([-204,209,-170],[-110,367,-188],34),([-152,220,-162],[-109,370,-190],35),([-157,245,-197],[-108,370,-189],43),([-74,232,-168],[-110,376,-190],40),([-217,223,-159],[-106,379,-190],40),([-133,256,-187],[-108,370,-191],63)]
 img=Image.new('RGB',(1296,520),'#edf2f3')
 for j,c in enumerate(candidates):
  img.paste(shot(c,432,260,1),(j%3*432,j//3*260))
 img.save('pchoose.jpg',quality=95)
def proof():
 popt.dualhead=head4010()
 img=Image.new('RGB',(1880,1410),'#f1f5f6');d=ImageDraw.Draw(img)
 put(d,43,21,'Rear camera     /     A shallow view across the sheet',46,True)
 put(d,44,92,'Trident R2 250     •     15 × 15 × 22 mm module     /     77° horizontal field assumed     /     Simulated frames',25)
 for i,(dz,cp,show,cxy) in enumerate([(0,0,1,[0,25]),(0,1,1,[0,25]),(0,1,0,[125,125]),(7.7,1,0,[125,125])]):
  movebed(dz,cp,show,cxy)
  c=([-73,217,-166],[-108,376,-190],37)if show else lens()
  x=43+i%2*914;y=155+i//2*578
  a=shot(c,880,495,1.4)
  img.paste(a,(x,y))
  put(d,x+2,y+503,['Dual 4010   /   Rear pocket','CPAP   /   Hose installed','CPAP   /   Saved level bed, 7.95 mm below tip','CPAP   /   First layer, 0.25 mm below tip'][i],26,True)
 put(d,44,1313,'The lens sits 5.7 mm above the simulated first layer and looks down 1.6°. The existing rear panel stays in place.',24)
 put(d,44,1353,'Teal is the printed support. Orange marks the retaining fork and the space reserved for a flexible USB lead.',23)
 save(img,'Rear camera views.jpg','pviews')
def study():
 img=Image.new('RGB',(1878,1340),'#f1f5f6');d=ImageDraw.Draw(img)
 put(d,43,19,'How low should the lens sit?',47,True)
 put(d,44,91,'CPAP     /     250 × 250 mm level bed     /     0.25 mm tip gap     /     Camera turned 24° toward the centre',25)
 movebed(7.7,True,False,[125,125])
 for i,(z,name) in enumerate([(-220,'14.3 mm below   /   Underside and probe'),(-205.70,'Level with the sheet   /   Edge only'),(-200,'5.7 mm above   /   Proposed position'),(-194,'11.7 mm above   /   More surface visible')]):
  x=43+i%2*914;y=155+i//2*568
  img.paste(shot(lens(77,origin+[0,0,z+200]),880,495),(x,y))
  put(d,x+2,y+502,name,25,True)
 put(d,44,1286,'Optical comparison only. The assembled bracket is designed for the 5.7 mm position. Actual focus and lens distortion will vary.',22)
 save(img,'Lens height.jpg','pheights')
if __name__=='__main__':
 layout();proof();study()
