from pathlib import Path
s=Path('../ideas/studio.py').read_text().replace("os.path.abspath(name+'.stl')","os.path.abspath(name+'.stl' if os.path.isfile(name+'.stl') else '../ideas/'+name+'.stl')")
s=s.replace("['base16','ends']","['base16','post','-1endtop','1endtop']").replace("['side2','side3']","['end2','end3']").replace("place('support',rubber,.3);place('spacer',grill)","place('interior',rubber,.3) if os.path.isfile('interior.stl') else None\nplace('spacer',grill)")
s=s[:s.index("for k in sys.argv[1:]:")]+"""
sz=int(os.getenv('SZ','840'))
def sides(name):
 for i in [-1,1]:
  render(name+('L' if i<0 else 'R'),(i,-.09,.11),(i*1.93,.68,.51),1.72,(sz,int(sz*.7)))
def corner(name,s=-1):
 render(name+'corner',(.79*s,-1,.46),(s*1.70,.024,.52),1.74,(sz,int(sz*.74)))
def face(name):
 render(name+'face',(0,-1,.10),(0,-.12,.53),4.35,(sz,int(sz*.31)))
def view(name):
 render(name+'view',(-.37,-1,.35),(-.084,0,.58),4.62,(sz,int(sz*.406)))
for k in sys.argv[1:]:
 if k=='ref' or k=='old':
  obs=[place('../black',plastic,.3),place('../red',red,.14)]
 else:
  obs=[place(k+'body',plastic,.29),place(k+'red',red,.13),place(k+'back',grill,.16)]
 if k=='ref':
  sides('ref');corner('ref')
 else:
  for a in os.getenv('VIEWS','view face corner').split():globals()[a](k)
 for obj in obs:b.data.objects.remove(obj,do_unlink=True)
"""
Path('look.py').write_text(s)
