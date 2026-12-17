"""Read the V37 installed STEP and compare the two existing tilt sweeps.
Run python3 check.py from any directory. Python standard library only, millimetres.
This is a rigid geometry calculation, not a load or thermal test.
"""
from pathlib import Path
from math import acos, atan2, cos, degrees, radians, sin, sqrt
from csv import reader
from re import findall

root = Path(__file__).resolve().parent.parent
main = root / "Hybrid Main" / "CAD"
step = (main / "V37 Hybrid V2 installed.step").read_text(encoding="latin-1")

def radii(surface, expected, n):
    values = findall(surface + r"\('',#\d+,([\d.E+-]+)\)", step)
    matches = [float(x) for x in values if abs(float(x) - expected) < 0.00001]
    assert len(matches) == n, (surface, expected, matches)
    return sum(matches)/n

ball = radii("SPHERICAL_SURFACE", 8, 3)
socket = radii("SPHERICAL_SURFACE", 8.075, 6)
mouth = radii("CIRCLE", 6.949237, 3)
lip = sqrt(socket**2 - mouth**2)
seated = ball - socket
lifted = lip - sqrt(ball**2 - mouth**2)
print("Installed radii, ball / socket / lip     %8.5f %8.5f %8.5f" % (ball, socket, mouth))
print("Lip height from socket centre          %8.5f" % lip)
print("Level Z at bottom / top / full span    %8.5f %8.5f %8.5f" % (seated, lifted, lifted-seated))
# At level the upper contact circle lies on the ball, below its top flat.
assert 0 < lip-lifted < 7 and mouth > 3.5

# Section in the tilt plane. Sleeve radius and ends from Hybrid V2/Source/hybrid.py.
# Check the closest projection really is on the 8 mm long cylindrical land.
for offset in [0., seated]:
    a = radians(30.)
    h = lip - offset
    along = mouth*sin(a) + h*cos(a)
    assert 7. < along < 15.
    gap = mouth*cos(a) - h*sin(a) - 3.5
    first = degrees(acos(3.5 / sqrt(mouth**2 + h**2)) - atan2(h,mouth))
    print("Z %+.3f  sleeve to lip at 30 deg %8.5f, first tangency %.3f deg" % (offset, gap, first))

def rows(path):
    with path.open(newline="") as stream:
        data = reader(stream)
        next(data)
        return [list(map(float,row)) for row in data]

radial = rows(main / "Travel.csv")
comparison = rows(root / "MK1 comparison" / "Travel and contact.csv")
assert len(radial) == len(comparison) == 10801
assert all(a[:2] == b[:2] and a[5:8] == b[4:7] for a,b in zip(radial,comparison))
for title, data, start in [("R2 radial", radial, 5), ("Fixed-pivot study", comparison, 7)]:
    for i, station in enumerate(["FL", "FR", "rear"]):
        x = [line[start+i] for line in data if line[0] == 30]
        assert len(x) == 360
        print("%-18s %-4s  min %8.4f   max %8.4f   span %8.4f" % (title,station,min(x),max(x),max(x)-min(x)))
gap, tilt, heading, i = min((line[i], line[0], line[1], i) for line in radial for i in range(8,11))
print("Minimum stop gap %.4f at %.0f deg tilt, heading %.0f, %s" % (gap,tilt,heading,["FL","FR","rear"][i-8]))
print("Straight side tilt at 35 deg, rear stop gap %+.4f" % (14.5-85*(1-cos(radians(35)))))
