from pathlib import Path
import sys
s=Path('flushprint.py').read_text()
t='''def item(name,x,y):
 m=tr.load('compareDirect/change0.stl' if 'skirt' in name else 'Direct/'+name+'.stl')
 assert m.is_volume
 return (m,name,x,y)
t=[item(side+' skirt',170,160)]
if side=='Right':t.extend([item('Right fan spacer x2',49,251),item('Right fan spacer x2',291,69)])
'''
s=s[:s.index('m=orient')]+t+s[s.index('with zipfile.ZipFile'):]
s=s.replace('flushplate','directvar0').replace("' skirt'\nfolder","' integral grille'\nfolder").replace("objs='';", """d['wall_generator']='arachne'
 d['different_settings_to_system'][0]+=';wall_generator'
 objs='';""")
exec(s)
