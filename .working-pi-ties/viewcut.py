from design import *
sample=tr.load('coupon.stl')
sample=sample.intersection(tr.creation.box([45,12.1,13]).apply_translation([-116,-.95,-577.2]))
sample.apply_translation([116,0,574.4]);sample.export('cut.stl')
tie=tr.load('tie0.stl')
tie=tie.intersection(tr.creation.box([30,8,22]).apply_translation([-9,5.1,-7.2]));tie.export('loop.stl')
s=Path('shot.py').read_text().split('panel=place')[0]
s+="""
panel=place('cut',dark)
render('cutEmpty',(-.07,.03,-.022),(.16,1,.4),.37,(900,460))
strand=place('loop',mat('Tie',(.02,.66,.49)))
render('cutTie',(-.07,.03,-.022),(.16,1,.4),.37,(900,460))
"""
Path('cutaway.py').write_text(s)
