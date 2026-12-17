FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

// Pose either the C pivot dock or its V14 predecessor at the original printer datum.
// The horn follows the roller center. Springs use axial scaling for visualization.
const travelLimits = { (millimeter) : [0, 0, 13] } as LengthBoundSpec;

function nearDock(c is Vector, x is number, y is number, z is number) returns boolean
{
    return norm(c - vector(x,y,z) * millimeter) < 0.34 * millimeter;
}

annotation { "Feature Type Name" : "Crossbow pin travel" }
export const crossbowPinTravel = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Pin drop (0 parked, 13 down)" }
        isLength(definition.drop, travelLimits);
    }
    {
        const allItems = evaluateQuery(context, qBodyType(qEverything(EntityType.BODY), BodyType.SOLID));
        if (size(allItems) == 24)
        {
            var rockerSet = [];
            var crankSet = [];
            for (var solid in allItems)
            {
                const extent = evBox3d(context, { "topology" : solid, "tight" : true });
                const mid = (extent.minCorner + extent.maxCorner) / 2;
                if (nearDock(mid,-363.851,25.81,-100.063) || nearDock(mid,-363.242,25.81,-100.098) || nearDock(mid,-354.741,27.45,-101.733) || nearDock(mid,-358.437,23.55,-96.317) || nearDock(mid,-358.437,23.95,-96.317))
                    rockerSet = append(rockerSet, solid);
                if (nearDock(mid,-361.863,18.05,-89.858) || nearDock(mid,-361.841,18.35,-89.911) || nearDock(mid,-366.530,22.05,-80.433) || nearDock(mid,-361.531,18.155,-92.007) || nearDock(mid,-366.530,19.05,-80.433))
                    crankSet = append(crankSet, solid);
            }
            if (size(rockerSet) != 4 || size(crankSet) != 4)
                throw regenError("Use the parked C import at its original location.");
            const distanceDown = definition.drop / millimeter;
            if (distanceDown > 0.00001)
            {
                const heightLeft = 13 - distanceDown;
                const radiusTip = sqrt(22.56*22.56 + 1.4*1.4);
                const rockerAngle = asin((heightLeft - 1.4)/radiusTip) + asin(1.4/radiusTip);
                const slotAngle = rockerAngle + 52.070593769 * degree;
                const crankAngle = slotAngle + asin((4.55*sin(slotAngle)-23*cos(slotAngle))/17.5);
                const axisC = line(vector(-369,0,-120.809)*millimeter, vector(0,-1,0));
                const axisS = line(vector(-364.45,0,-97.809)*millimeter, vector(0,-1,0));
                opTransform(context,id+"pivotC",{"bodies":qUnion(rockerSet),"transform":rotationAround(axisC,rockerAngle - 34.42806308912627*degree)});
                opTransform(context,id+"servoC",{"bodies":qUnion(crankSet),"transform":rotationAround(axisS,crankAngle - 96.82465861479702*degree)});
            }
            return;
        }
        if (size(allItems) == 20)
        {
            var rockerSet = [];
            var crankSet = [];
            for (var solid in allItems)
            {
                const extent = evBox3d(context, { "topology" : solid, "tight" : true });
                const mid = (extent.minCorner + extent.maxCorner) / 2;
                if (nearDock(mid,-364.076,25.7,-100.084) || nearDock(mid,-355.310,27.95,-101.795))
                    rockerSet = append(rockerSet, solid);
                if (nearDock(mid,-365.239,18.55,-89.654) || nearDock(mid,-367.027,22.05,-80.500))
                    crankSet = append(crankSet, solid);
            }
            if (size(rockerSet) != 2 || size(crankSet) != 2)
                throw regenError("Use the parked C import at its original location.");
            const distanceDown = definition.drop / millimeter;
            if (distanceDown > 0.00001)
            {
                const heightLeft = 13 - distanceDown;
                const radiusTip = sqrt(22.15*22.15 + 1.4*1.4);
                const rockerAngle = asin((heightLeft - 1.4)/radiusTip) + asin(1.4/radiusTip);
                const slotAngle = rockerAngle + 52.070593769 * degree;
                const crankAngle = slotAngle + asin((4.55*sin(slotAngle)-23*cos(slotAngle))/17.5);
                const axisC = line(vector(-369,0,-120.809)*millimeter, vector(0,-1,0));
                const axisS = line(vector(-364.45,0,-97.809)*millimeter, vector(0,-1,0));
                opTransform(context,id+"pivotC",{"bodies":qUnion(rockerSet),"transform":rotationAround(axisC,rockerAngle - 35.127379748443*degree)});
                opTransform(context,id+"servoC",{"bodies":qUnion(crankSet),"transform":rotationAround(axisS,crankAngle - 98.468411323749*degree)});
            }
            return;
        }
        var drive = [];
        var slider = [];
        var coils = [];
        for (var part in evaluateQuery(context, qBodyType(qEverything(EntityType.BODY), BodyType.SOLID)))
        {
            const boxExtent = evBox3d(context, { "topology" : part, "tight" : true });
            const c = (boxExtent.minCorner + boxExtent.maxCorner) / 2;
            if (nearDock(c,-357.286,-6.395,-84.014) || nearDock(c,-349.013,-4.23,-80.209) || nearDock(c,-349.013,-3.65,-80.209))
                drive = append(drive, part);
            if (nearDock(c,-348.065,12.575,-86.709) || nearDock(c,-346.85,27.95,-96.709) || nearDock(c,-348,3.6,-86.709) || nearDock(c,-348,16.8,-86.709))
                slider = append(slider, part);
            if (nearDock(c,-348,3.6,-100.609) || nearDock(c,-348,16.8,-100.609))
                coils = append(coils, part);
        }
        if (size(drive) != 3 || size(slider) != 4 || size(coils) != 2)
            throw regenError("Use the parked 36 Crossbow import in its original location.");
        const drop = definition.drop / millimeter;
        if (drop > 0.00001)
        {
            const pivot = line(vector(-364.45,0,-86.709) * millimeter, vector(0,-1,0));
            const angle = asin((6.5 - drop) / 16.75) - asin(6.5 / 16.75);
            opTransform(context,id + "horn",{"bodies" : qUnion(drive), "transform" : rotationAround(pivot,angle)});
            opTransform(context,id + "linear",{"bodies" : qUnion(slider), "transform" : transform(vector(0,0,-1) * definition.drop)});
            opTransform(context,id + "spring",{"bodies" : qUnion(coils), "transform" : scaleNonuniformly(1,1,(18.8-drop)/18.8,vector(0,0,-110.009) * millimeter)});
        }
    });
