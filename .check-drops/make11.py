from rout import *
a=json.load(open('nine.json'))
print(a['K04'][9:13])
a['K04'][10]=[-150.68,234,-509.3];a['K04'][11]=[-150.68,226,-509.3]
json.dump(a,open('b11.json','w'))
