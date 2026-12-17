from assemble import *
init('n4')
a=makecables()
t=selected()
test(a+[item[0] for item in t])
