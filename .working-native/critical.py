from setup import *
init('n2')
for k,o in R.items():
 if o['radius']<.7*o['diameter']:print(k,round(o['radius'],3),o['diameter'])
