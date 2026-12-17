from pathlib import Path
p=Path('illum/eval.py');s=p.read_text().replace('redefine()\nkeys=list(bars)[:7]',"""redefine()
# Wide upper field and paired low side grazing fills. Y beyond nominal print area at both ends.
for k in ('lowsL','lowsR','right'):
 c,a,l,n,w=bars[k];l=350 if k.startswith('low') else 300;c[1]=195 if k.startswith('low')else 180
 bars[k]=c,a,l,n,w
for k,x in [('tailL',-418),('tailR',28)]:
 c=np.array([x,344,-247]);a=Z;n=unit(target-c-a*(a@(target-c)))
 bars[k]=c,a,100,n,20
keys=['front','left','right','lowsL','lowsR','tailL','tailR']""").replace("'illum/f'","'illum/g'").replace("def cutoff(key):return","def cutoff(key):return").replace("'front':23,","'tailL':-12,'tailR':-12,'front':23,")
Path('illum/opt.py').write_text(s)
s=Path('illum/clear.py').read_text().replace('from eval import','from opt import').replace('if __name__==', 'if __name__==').replace('for k in keys[:7]','for k in keys[:5]').replace('for key in keys:', 'for key in keys[2:]:')
Path('illum/dist.py').write_text(s)
