from pathlib import Path
import configparser,jinja2
c=configparser.RawConfigParser(strict=True)
d=Path('../outputs/R2 250/Camera and light shortlist')
c.read(d/'Klipper/trident_lights.cfg')
def invalid(message): raise ValueError(message)
env=jinja2.Environment('{%', '%}', '{', '}',undefined=jinja2.StrictUndefined)
t=env.from_string(c['gcode_macro TRIDENT_LIGHTS']['gcode'])
def test(**p):return [v.strip()for v in t.render(params=p,action_raise_error=invalid).splitlines()if v.strip()]
assert len(test(LEVEL='0'))==3
assert all('WHITE=1.0 SYNC=0' in v for v in test(LEVEL='100'))
assert test(LEFT='42.5')==['SET_LED LED=trident_left WHITE=0.425 SYNC=0']
assert test(REAR='0',LEVEL='50')[-1]=='SET_LED LED=trident_rear WHITE=0.0 SYNC=0'
for args in [{},{'LEVEL':'-1'},{'RIGHT':'101'},{'LED':'2'},{'LEFT':'nan'},{'REAR':'xx'}]:
 try:test(**args)
 except ValueError:continue
 raise ValueError(args)
for k in ['TRIDENT_CAPTURE','TRIDENT_DARK']:
 print(c['gcode_macro '+k]['gcode'])
print(test(LEFT='100',RIGHT='65',REAR='80'))
