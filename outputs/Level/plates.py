from pathlib import Path
import sys,zipfile,json,numpy as np,io,math,uuid
from PIL import Image,ImageDraw,ImageFont
ROOT=str(Path('../..').resolve())
sys.path.insert(0,ROOT+'/trident r2 chris/_scripts')
from geom import weld,rotz,read_stl
TEMPLATE=ROOT+'/Trident R2 - Eco and Lower Bay Print Set/Trident R2 - H2S print plates.3mf'
BED_W,BED_H=340,320
orig=Path(ROOT+'/trident r2 chris/_scripts/plates.py').read_text()
exec(orig[orig.index('tz = zipfile.ZipFile'):orig.index('# --------------------------- run')])
name='Twin 12032 - print twice'
r={'fname':name,'tris':read_stl(name+'.stl')}
pl=[dict(r=r,tx=20.0,ty=44,deg=0)]
tmpl_project.update({'wall_loops':'4','sparse_infill_density':'15%','sparse_infill_pattern':'gyroid','enable_support':'0','support_filament':'0','support_interface_filament':'0','enable_prime_tower':'0','brim_type':'outer_only','brim_width':'8','brim_object_gap':'0.1','wall_generator':'arachne','bridge_angle':'90','bridge_speed':['28','28','28'],'outer_wall_speed':['95','95','95'],'inner_wall_speed':['180','180','180']})
thumb=Image.open('ref/look0.png')
thumb.thumbnail((500,500))
t=Image.new('RGB',(512,512),thumb.getpixel((0,0)));t.paste(thumb,((512-thumb.width)//2,6))
write_3mf('Twin 12032 - H2S.3mf',name,[('One per side - run twice',pl,1,t)],{0:'#13848D'})
