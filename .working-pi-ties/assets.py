from export import *
def place(m,n):
 m.apply_translation([116,0,574.4]);m.export(n+'.stl')
m=tr.load('live.stl')
place(m,'skin')
obs=models()
for j in (0,1):place(tr.load('demo%d.stl'%j),'tie%d'%j)
for i in range(4):place(next(m for n,m in obs.items() if n.startswith('USB %d '%(i+1))),'wire%d'%i)
pc=tr.util.concatenate([m for n,m in obs.items() if not n.startswith('USB ')])
place(pc,'pc')
src=Path('../.working-bridges/shots.py').read_text()
src=src[:src.index('panels=')]+src[src.index('def point(ob'):src.index("render('Overview")]
src=src.replace('(.041,.05,.061)','(.067,.077,.091)').replace('samples=10','samples=8')
src+="""
panel=place('skin',dark)
render('empty',(-.006,.031,-.014),(-.12,1,.86),.595,(940,536))
usbs=mat('teal',(.035,.62,.44))
ties=[place('tie%d'%j,usbs) for j in range(2)]
render('loaded',(-.006,.031,.021),(-.12,1,.78),.595,(940,536))
for j,c in enumerate([(.03,.24,.72),(.95,.36,.02),(.1,.72,.41),(.9,.045,.04)]):place('wire%d'%j,mat('jacket%d'%j,c))
place('pc',dark2)
render('fitted',(.066,.03,.04),(-.28,1,.53),.86,(1160,625))
"""
Path('shot.py').write_text(src)
