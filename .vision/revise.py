from internal import *
camera(config[0])
s=cq.importers.importStep('old70.step').solids().vals()
rec=pickle.load(open('old70.pkl','rb'))
for t,(k,v,f,c) in zip(s[10:],rec[10:]):parts.append((k,t,c,'cradle' in k or 'wedge' in k))
write()
