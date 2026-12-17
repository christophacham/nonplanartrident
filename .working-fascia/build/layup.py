from pathlib import Path
import sys
s=Path('flushprint.py').read_text()
t='''def item(name,x,y):
 m=tr.load('upgrade/'+name+'.stl')
 assert m.is_volume
 return (m,name,x,y)
if side in ['Right','Left']:
 t=[item(side+' grille',170,160),item(side+' center clamp',44,246),item(side+' end clamp x2',83,260),item(side+' end clamp x2',123,269)]
 if side=='Right':t.extend([item('Right fan spacer x2',295,55),item('Right fan spacer x2',218,52)])
if side=='Rear':
 t=[item('Rear grille',170,160)]
if side=='Mesh':
 t=[item('Side mesh x2',170,77),item('Side mesh x2',170,160),item('Rear mesh x2',123,243),item('Rear mesh x2',217,243)]
'''
s=s[:s.index('m=orient')]+t+s[s.index('with zipfile.ZipFile'):]
s=s.replace('flushplate','Uplate').replace("objs='';", """if side=='Mesh':
  d['wall_generator']='arachne'
  d['different_settings_to_system'][0]+=';wall_generator'
  d['brim_type']='no_brim'
  d['brim_width']='0'
 objs='';""")
exec(s)
