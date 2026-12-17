from d16 import *
exec((root/'outputs/Level/plots.py').read_text().split('from twin import *')[1].split('if __name__')[0].replace('../Close/movie.py',str(root/'outputs/Close/movie.py')))
import sys
def views(m,tag):
 parts=[(m,'#dc683e')]
 ducts=[(mk(i),'#3D4C61') for i in (36,37)]
 parts2=parts+ducts+[(tm.load('g%d.stl'%i),('#999fae' if i in [2,6,5,8] else '#2c343c')) for i in [0,1,2,3,5,6,7,8,54,55]]
 for name,b,eye,fo,sc,w,h in [('IG',parts2,(0,-240,38),(0,-15,38),45,990,1250),('Rear',parts,(0,200,23),(0,-25,23),13,2200,894),('Angle',parts,(75,205,-20),(0,-22,25),17,1750,810),('Detail',parts,(-36,170,-74),(16.135,-20,19.5),6.9,1290,912),('Below',parts2,(55,-200,-60),(0,-22,21),15,1950,832)]:
  im=render(b,eye,fo,sc,w,h,bg='#eef2f5')
  im.save(tag+name+'.png');im.thumbnail((700,482));im.save(tag+name+'s.png')
if __name__=='__main__':views(tm.load(sys.argv[1]),sys.argv[2])
