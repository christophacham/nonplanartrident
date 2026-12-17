from rout import *
a=json.load(open('nine.json'))
print(a['K04'][9:13])
a['K04'][10]=[-150.735,234,-509.26];a['K04'][11]=[-150.69,226,-509.3]
json.dump(a,open('b12.json','w'))
