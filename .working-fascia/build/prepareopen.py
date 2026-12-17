import pathlib
s=pathlib.Path('../four.py').read_text().replace("['black','red']","['openblack','fineaccent']").replace('../outputs/','../../outputs/').replace('R2 250 - Slim front','R2 250 - Curved front').replace("'1 0 0 0 1 0 0 0 1 170 160 ","'1 0 0 0 1 0 0 0 1 170 160 ")
exec(s)
