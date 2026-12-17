from rout import *
a=json.load(open('nine.json'))
print(a['K04'][9:13])
a['K04'][10]=[-150.3,236,-513.45];a['K04'][11]=[-150.15,225.2,-513.5]
json.dump(a,open('b10.json','w'))
