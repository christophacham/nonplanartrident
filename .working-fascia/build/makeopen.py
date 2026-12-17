from openrear import *
cuts=[drill(i,0,-529,-523,3.18) for i in [-147,147]]+[drill(i,0,-524,-518,1.72) for i in [-86,86,-147,147]]
v=usb(closed(loadb('main').cut(*cuts).clean()))
ext(v,'openblack')
assert tr.load('openblack.stl').is_volume
