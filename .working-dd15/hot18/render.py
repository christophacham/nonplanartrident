from design import *
import vtk
from vtk.util import numpy_support as vn
from PIL import Image
def rgb(h):return [int(h[i:i+2],16)/255 for i in (1,3,5)]
exec('def actor'+(root/'outputs/Close/movie.py').read_text().split('def actor')[1].split('win=vtk')[0].replace('SetFeatureAngle(43)','SetFeatureAngle(28)'))
exec('def cad'+Path('../mockcam.py').read_text().split('def cad')[1].split('def sheet')[0])
bg='#f3f6f7'
def draw(lst,tag,eye,target,sc,w,h,sh=True):
 if Path(tag+'.png').exists():return
 print(tag,flush=True)
 m=cad([(view(i),'#'+col(i)) for i in lst],eye,target,sc,w,h,sh)
 v=Image.fromarray(m)
 v.save(tag+'.png')
 v.thumbnail((350,350));v.save(tag+'s.png')
if __name__=='__main__':
 for k in codes:
  allp=group(k)
  draw(allp,k+'front',(0,-500,79),(0,0,79),86,860,1660)
  draw(allp,k+'side',(500,10,79),(0,10,79),86,860,1660)
  draw(hot[k],k+'detail',(85,-400,32+zref[k]),(0,0,32+zref[k]),35,670,1280)
  draw(hot[k]+[mount[k]]+fast[k]+['stock10','stock32','stock33','../flush'],k+'cut',(425,-114,37.5),(0,0,37.5),46,1090,1150)
  draw(hot[k],k+'tip',(100,-300,6+zref[k]),(0,0,6+zref[k]),9,1280,650)
