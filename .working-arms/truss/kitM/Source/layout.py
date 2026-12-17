import numpy as np,math
from math import cos,sin,pi
ANG=math.atan2(85.,120.)
C,S=cos(ANG),sin(ANG)
def tolocal(x,y):return x*C+y*S,-x*S+y*C
def nut(r):return (-82.2,0) if r else tolocal(-43,-34.8)
def outline(r,f=0):
 if r:
  return [(-124.05,-20.0003),(-101.7,-20.0003),(-97.6,-11.2),(-97.6,12),(-93,16.9+f),(-73,18.9+f),(-29,18.25+f),(20,15.0),(47.35,15.),(47.35,-15.),(23,-15.),(-34,-18.6-f),(-64,-21.3-f),(-87,-32.4),(-124.05,-32.4)]
 return [tolocal(-84.9,-50.8),tolocal(-84.9,-36.8-f),(-74,8.7+f),(-63,17.8+f),(-39,19.1+f),(20,15.),(47.35,15.),(47.35,-15.),(22,-15.),(-29,-18.-f),(-46,-20.-f),tolocal(-33.0,-50.8)]
def roof(r):return [(-130,11.4 if r else 11.6),(-90,13.6 if r else 11.6),(-61,13.6 if r else 12.),(-36,11.7),(38,-1.65),(49,-1.65)]
if __name__=='__main__':
 for r in [0,1]:print(r,nut(r),np.round(outline(r),2))
