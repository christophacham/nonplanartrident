"""Installed R2 250 harness continuations, X right / Y rear / Z up, mm."""
from math import sin, cos, pi
def build(add,tie):
    add('M01','Motion','B motor upper','motor',4.2,[
        (-362.51,376,-217.67),(-371.4,376,-217.67),(-371.4,385.7,-217.67),
        (-371.4,385.7,-477),(-369.5,374,-493),(-369.5,374,-531)],8)
    add('M02','Motion','A motor upper','motor',4.2,[
        (-27.49,376,-217.67),(-18.4,376,-217.67),(-18.4,390.1,-217.67),
        (-18.4,390.1,-475),(-14.1,376.1,-491),(-14.1,376.1,-531)],8)

    # Reuse the inside cable frame anchors on the two rear uprights.
    for i,z in enumerate((-226.97,-346.97,-466.97)):
        tie('TM%02d'%(i+1),(-371.4,385.7,z),(0,0,1),2.45)
        tie('TM%02d'%(i+4),(-18.4,390.1,z),(0,0,1),2.45)
    # Begin at the last full round section of the existing 37.
    servo=[(-373.4,390.1,-495)]+[(-373.4,390.1-2.6*(1-cos(i*pi/12)),-495.3-2.6*sin(i*pi/12)) for i in range(7)]
    add('M03','Motion','Cutter servo extension','sleeve',3.2,servo+[
        (-377.7,380,-497.9),(-377.45,373,-497.9),(-377.45,373,-506),(-375.2,373,-520),(-375.2,373,-531)],5)
    # Continue the installed offset rear drop of 42. The clip is at Z -427.
    cuff=[(-165.5,364,-483)]+[(-165.5+9.5*(1-cos(i*pi/16)),364,-483.5-9.5*sin(i*pi/16)) for i in range(9)]
    add('M04','Motion','SHT36 fixed drop','sleeve',6,cuff+[
        (-17.8,371.6,-493),(-17.8,371.6,-531)],6.5)
    for j,x in enumerate((-144.,-80.,-40.)):
        tie('TM%02d'%(j+7),(x,364+(x+156.0)*7.6/138.2,-493),(138.2,7.6,0),3.4)


def build_xy(add,tie):
    # Sensorless XY, no duplicated switches.
    pass

def blowers(add,tie):
    # Side exits at −414 correspond to the 81–91 mm open channels in the twin ducts.
    add('M06','Cooling','Left 12032 upper','sleeve',2.6,[
        (-373.2,246,-414),(-373.2,258,-414),(-373.2,302,-450),
        (-373.8,314,-489),(-373.8,376.8,-489),(-373.8,376.8,-509),(-373.2,376.8,-520),(-373.2,376.8,-531)],8)
    add('M07','Cooling','Right 12032 upper','sleeve',2.6,[
        (-21,236,-414),(-21,258,-414),(-21,303,-449),
        (-21,314,-479),(-21,376.5,-479),(-21,376.5,-531)],8)
    add('M08','Cooling','Eco upper','sleeve',2.6,[
        (-78,358,-448),(-71,358,-448),(-63,363,-470),(-63,363,-490),
        (-22.2,363,-487),(-22.95,365.1,-493),(-22.65,369.5,-499.5),(-22.65,369.45,-510),(-22.2,370.5,-522),(-22.2,370.5,-531)],7)
    for j,(x,h) in enumerate([(-373.8,-489),(-21.,-479)]):
        for k,y in enumerate((327,358)):
            tie('TM%02d'%(14+j*2+k),(x,y,h),(0,1,0),1.65)
    tie('TM18',(-46,363,-488.19),(1,0,.074),1.65)

def build_head(add,tie):
    """Parked 30A. The modeled connector envelopes show cable approach only."""
    def pt(u):
        return (u[0]-195.004,u[1]+153.251,u[2]-204.809)
    def bundle(code,label,color,diameter,path,bend):
        add(code,'Toolhead',label,color,diameter,[pt(p) for p in path],bend)
    # Tab 31 has only three 0.8 mm stubs. The white stub represents
    # the start of the sensor route. Keep its existing geometry.
    for i,(name,col) in enumerate([('Heater A','red'),('Heater B','black'),('Hotend sensor envelope','green')]):
        k=1-i
        x=[8.8,7.4,3.3][i]
        z=[84.5,82.2,81.2][i]
        bundle('H0'+str(i+1),name,col,.8,[
            (11.8,9.97+1.1*k,24.37),(11.8,9.97+1.1*k,31),(11.8+1.4*k,10.+.4*k,42),
            (5.7+1.25*k,14.6,48.8),(5.7+1.25*k,20.1,53.75),(8.45+1.2*k,22.85,55.95),
            (8.45+1.2*k,30,64.75),(8.45+1.2*k,45.95,64.75),(8.45+1.2*k,55.3,71.35),
            (x,66.5,z),(x,60.88,z)],2.9)
    # The current CPAP toolhead has only its 2510 fan. The two
    # individual 4010s belong to the alternate head in 30B.
    for i,(name,col) in enumerate([('2510 hotend fan +','red'),('2510 hotend fan return','black')]):
        a=(i-.5)*1.22
        bundle('H0'+str(i+4),name,col,.75,[
            (-12.79,-17.7,38-a),(-14.3+a,-17.7,38-a),(-14.3+a,-14.,38-a),
            (-13+a,4.7,41.65-a),(-12.45+a,8,44.95-a),(-5.3+a,15.15,52.1-a),
            (-5.3+a,20.1,54.3-a),(-8.6+a,23.4,56.5-a),(-8.6+a,30,64.75),
            (-8.6+a,48.7,64.75),(-8.6+a,61.9,76.85),(-4.2,66.5,81.25-a*1.7),
            (-4.2,60.88,81.25-a*1.7)],2.2)
    bundle('H06','Carriage sensor envelope','sky',1.6,[
        (-5.5,43.69,70.8),(-5.5,49,70.8),(-10.15,59,77),
        (-15,65,86),(-21.25,65,90.05),(-21.25,60.88,90.05)],2.5)
    bundle('H07','Nebula extruder motor','black',2.4,[
        (-11.57,34.95,127.6),(-16.,34.95,132.9),(-22.35,42.1,124.7),
        (-22.35,61.9,104.9),(-22.35,70,97.75),(-20.15,70,85.1),(-20.15,60.88,85.1)],4)
    tie('TM19',pt((8.45,39,64.75)),(0,1,0),1.85)
    tie('TM20',pt((-8.6,39,64.75)),(0,1,0),1.3)
