from pathlib import Path
src=Path('../four.py').read_text()
src=src[:src.index("m=[tr.load")]+"""out=Path('../../outputs/R2 250/Curved front')
m=[tr.load(str(out/(k+'.stl'))).apply_translation([x,0,0]) for k,x in [('B left front corner',-48),('A right front corner',48)]]
"""+src[src.index('ext=tr.util'):]
src=src.replace('../outputs/H2S','../../outputs/H2S').replace("name='R2 250 - Slim front'","name='R2 250 - Front corners'").replace("['Main - black','Accent - red']","['B left','A right']").replace("1 if i==1 else 3","1")
exec(src)
