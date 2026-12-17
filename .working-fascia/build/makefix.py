from close import *
cuts=[drill(i,0,-529,-523,3.18) for i in [-147,147]]+[drill(i,0,-524,-518,1.72) for i in [-86,86,-147,147]]
v=closed(loadb('main').cut(*cuts).clean())
ext(v,'fixblack')
assert tr.load('fixblack.stl').is_volume
