from pathlib import Path
s=Path('cefview.py').read_text()
s='from zoptic import *\ncc=focals(77)\n'+Path('renderprint.py').read_text().split('cc[2]=newC')[1].split('a=Image.new')[0]+s[s.rindex('a=Image.new'):]
s=s.replace('[2,4,5]','[0,1,2]').replace('96°','77°').replace('70 CEF/C E F views','ZEMNIO CEF/Nozzle views').replace('cefsmall','zv')
exec(s.replace('m=ray.render(cc[i]', 'm=ray.render(cc[j]'))
