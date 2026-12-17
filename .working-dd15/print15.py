from common import *
from PIL import Image,ImageDraw,ImageFont
import math,zipfile,json,io,uuid
src=root/'trident r2 chris'/'_scripts'
exec((src/'geom.py').read_text())
TEMPLATE=str(root/'outputs/DownDraft14/Nonplanar cover - H2S.3mf')
BED_W,BED_H=340,320
orig=(src/'plates.py').read_text()
exec(orig[orig.index('tz = zipfile.ZipFile'):orig.index('# --------------------------- run')].replace('tol=1e-4','tol=1e-6').replace(':.5f',':.7f'))
name='DD15 - print face down'
path=out/(name+'.stl')
m=tm.load(path);q=m.extents;tx=170.-q[0]/2;ty=160.-q[1]/2
pl=[dict(r={'fname':name,'tris':read_stl(path)},tx=tx,ty=ty,deg=0)]
tmpl_project.update({'enable_support':'1','support_on_build_plate_only':'1','support_top_z_distance':'0.2','support_bottom_z_distance':'0.2','support_interface_spacing':'0.32','support_object_xy_distance':'0.35','support_threshold_angle':'35','support_type':'normal(auto)','support_style':'snug','support_interface_top_layers':'3','support_base_pattern_spacing':'2.2','support_critical_regions_only':'0','support_remove_small_overhang':'0'})
exec((root/'outputs/Level/plots.py').read_text().split('from twin import *')[1].split('if __name__')[0].replace('../Close/movie.py',str(root/'outputs/Close/movie.py')))
t=render([(m,'#cd592e')],(32,30,-300),(32,30,8),41,850,850,up=(1,0,0)).resize((512,512),Image.Resampling.LANCZOS)
write_3mf(out/'DD15 - H2S.3mf','DD15 - front cover',[('DD15 cover',pl,1,t)],{0:'#D15D31'})
