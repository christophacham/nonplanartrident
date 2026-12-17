from rout import *
a=json.load(open('six.json'))
a['K04'][10]=[-150.5,230,-513.2]
json.dump(a,open('b7.json','w'))
