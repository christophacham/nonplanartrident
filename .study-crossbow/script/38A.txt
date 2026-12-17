FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

// Keep this feature on the four-station study only. Coordinates are in the study datum.
// Each group is keyed to the as-imported bounding box centers rather than body order.
const markers = [
    [0, -129.125, 0.012, 28.405],
    [0, -126.413, -8.376, 24.6],
    [0, -126.774, -8.483, 24.6],
    [1, -118.187, -5.299, -2.4],
    [1, -118.187, -5.299, 19.7],
    [1, -116.509, -7.786, 19.7],
    [2, -118.187, -5.299, 13.15],
    [10, -124.58, -20.259, -25.15],
    [9, -125.145, -30.937, -24.8],
    [9, -121.602, -29.94, -26.15],
    [9, -114.243, 3.446, -23.3],
    [3, -31.428, -0.106, -18.75],
    [3, -24.187, -5.299, -18.4],
    [11, -30.58, -20.259, -25.15],
    [9, -31.145, -30.937, -24.8],
    [9, -27.602, -29.94, -26.15],
    [9, -20.243, 3.446, -23.3],
    [4, 61.386, 0.196, -9.686],
    [4, 69.813, -5.299, -18.4],
    [5, 57.036, -2.179, -1.235],
    [5, 65.205, -7.343, 1.529],
    [12, 63.42, -20.259, -25.15],
    [9, 62.855, -30.937, -24.8],
    [9, 66.398, -29.94, -26.15],
    [9, 73.757, 3.446, -23.3],
    [6, 129.355, -15.852, 5.405],
    [6, 136.045, -21.283, 1.6],
    [6, 136.406, -21.176, 1.6],
    [7, 149.927, -14.5, -4.9],
    [7, 163.813, -5.299, -14.9],
    [7, 142.983, -17.962, -4.9],
    [7, 153.927, -10.58, -4.9],
    [8, 142.983, -17.962, -12.3],
    [8, 153.926, -10.58, -12.3],
    [13, 157.42, -20.259, -25.15],
    [9, 156.855, -30.937, -24.8],
    [9, 160.398, -29.94, -26.15],
    [9, 167.757, 3.446, -23.3]
];
const rearTravel = [1.27020, 1.90466, 2.51776, 3.10886, 3.68073, 4.23508, 4.77319,
                    5.29422, 5.80051, 6.29355, 6.77399, 7.24097, 7.69641, 8.14139,
                    8.57697, 9.00165, 9.41714, 9.82495, 10.22507, 10.61642];
const positionLimits = { (unitless) : [0, 50, 100] } as RealBoundSpec;

function tilt(dx is number, rest is number, lift is number) returns ValueWithUnits
{
    const r = sqrt(dx*dx + rest*rest);
    return asin((rest+lift)/r) - asin(rest/r);
}

function moveGroup(context is Context, id is Id, members is array, tr is Transform)
{
    opTransform(context, id, { "bodies" : qUnion(members), "transform" : tr });
}

function hinge(x is number, y is number, z is number, a is ValueWithUnits) returns Transform
{
    const shaft = line(vector(x,y,z)*millimeter, vector(-sin(56*degree),-cos(56*degree),0));
    return rotationAround(shaft,a);
}

annotation { "Feature Type Name" : "Compare cutter cycle" }
export const compareCycle = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Cycle (0 parked, 50 down, 100 pressed)" }
        isReal(definition.stage, positionLimits);
        annotation { "Name" : "Hide cutter and duct sections", "Default" : false }
        definition.omit is boolean;
    }
    {
        var sets = [[],[],[],[],[],[],[],[],[],[],[],[],[],[]];
        const items = evaluateQuery(context, qBodyType(qEverything(EntityType.BODY),BodyType.SOLID));
        for (var item in items)
        {
            const ext = evBox3d(context, {"topology": item, "tight": true});
            const p = (ext.minCorner + ext.maxCorner) / (2*millimeter);
            for (var m in markers)
            {
                if (norm(p - vector(m[1],m[2],m[3])) < 0.17)
                {
                    sets[m[0]] = append(sets[m[0]],item);
                    break;
                }
            }
        }
        const counts = [3,3,1,2,2,2,3,4,2,12,1,1,1,1];
        for (var i=0; i<14; i+=1)
            if (size(sets[i]) != counts[i])
                throw regenError("Check group " ~ i ~ " in the mounted comparison import.");
        const h = max(0,13 - 0.26*definition.stage);
        if (h > 0.00001)
        {
            const liftMove = transform(vector(0,0,h)*millimeter);
            const rollerAngle = asin((h-6.5)/16.75) + asin(6.5/16.75);
            const rockerAngle = tilt(22.15,-1.4,h);
            const bearing = 52.070593769*degree + rockerAngle;
            const driveAngle = bearing + asin((4.55*sin(bearing)-23*cos(bearing))/17.5) - 15*degree;
            moveGroup(context,id+"singleHorn",sets[0],hinge(-151.200088,-6.337248,31.1,rollerAngle));
            moveGroup(context,id+"singlePin",sets[1],liftMove);
            moveGroup(context,id+"singleSpring",sets[2],scaleNonuniformly(1,1,1+h/7.3,vector(0,0,9.5)*millimeter));
            moveGroup(context,id+"direct",sets[3],hinge(-57.200088,-6.337248,-24.5,tilt(17.60,-2.90,h)));
            moveGroup(context,id+"rocker",sets[4],hinge(34.255585,-2.565127,-26,rockerAngle));
            moveGroup(context,id+"link",sets[5],hinge(36.799912,-6.337248,-3,driveAngle));
            moveGroup(context,id+"twinArm",sets[6],hinge(130.799912,-6.337248,8.1,rollerAngle));
            moveGroup(context,id+"twinSlide",sets[7],liftMove);
            moveGroup(context,id+"twinReturn",sets[8],scaleNonuniformly(1,1,1+h/5.8,vector(0,0,-15.2)*millimeter));
        }
        if (definition.omit)
        {
            opDeleteBodies(context,id+"refs",{"entities":qUnion([qUnion(sets[9]),qUnion(sets[10]),qUnion(sets[11]),qUnion(sets[12]),qUnion(sets[13])])});
        }
        else if (definition.stage > 50.00001)
        {
            const y = (definition.stage-50)*10.61642/50;
            var theta = 0;
            for (var i=0; i<19; i+=1)
                if (y>rearTravel[i])
                    theta = i + (y-rearTravel[i])/(rearTravel[i+1]-rearTravel[i]);
            const rear = transform(vector(sin(56*degree),cos(56*degree),0)*(y*millimeter));
            moveGroup(context,id+"seat",sets[9],rear);
            for (var j=0; j<4; j+=1)
            {
                const axle = line(vector((j-1.5)*94+15.854504,-30.937408,0)*millimeter,vector(0,0,1));
                moveGroup(context,id+("lever"~j),sets[10+j],rear*rotationAround(axle,theta*degree));
            }
        }
    });
