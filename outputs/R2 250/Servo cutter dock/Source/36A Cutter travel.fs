FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

// Pose the parked 19-body insert. Values are in the common printer coordinate system.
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
