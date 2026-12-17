from headscan import *
def sampleHead():
 for i,name,col in [(0,'Heater +','red'),(1,'Heater return','black'),(2,'Hotend sensor pair envelope','green')]:
  delta=1-i
  yield i,name,col,.80,[(11.8,9.97+1.1*delta,24.36),(11.8,9.97+1.1*delta,35),(11.8+1.2*delta,10.,42),(5.7+1.2*delta,14.6,48.8),(5.7+1.2*delta,20.1,53.75),(8.45+1.2*delta,22.85,55.95),(8.45+1.2*delta,30,64.75),(8.45+1.2*delta,45.95,64.75),(8.45+1.2*delta,55.3,71.35),(8.45+1.2*delta,65.75,83.45)],2.9
 for i,name,col in [(3,'Fan +','red'),(4,'Fan return','black')]:
  a=(i-3.5)*1.1
  yield i,name,col,.8,[(-12.78,-17.5,38+a),(-14,-16.2,38+a),(-13,4.7,41.65+a),(-12.45,8,44.95+a),(-5.3,15.15,52.1+a),(-5.3,20.1,54.3+a),(-8.6,23.4,56.5+a),(-8.6,30,64.75+a),(-8.6,48.7,64.75+a),(-8.6,61.9,76.85+a),(-4.2,65.75,81.25+a)],2.2
 yield 5,'Probe','sky',1.6,[(-9,43.8,70.8),(-9.15,46.5,70.8),(-20.15,58.6,81.25),(-21.25,65.75,90.05)],2.5
 yield 6,'Extruder','black',2.4,[(-15.2,34.95,131.85),(-22.35,42.1,124.7),(-22.35,61.9,104.9),(-22.35,64.65,97.75),(-20.15,65.75,85.1)],4
if __name__=='__main__':
 others={}
 for i,name,col,diam,p,b in sampleHead():
  print(i,name,flush=True);distances(p,diam,b,tol=.15,extras=others)
  others[name]=cable(p,diam,b)
