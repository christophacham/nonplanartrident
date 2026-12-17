FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

const stages39 = { (unitless) : [0, 25, 100] } as RealBoundSpec;
const points39 = [[0, 40.0, 18.0, 1.155],
[0, 8.35, 13.425, 4.9],
[0, 29.175, 18.0, -26.1],
[0, 29.175, 18.0, 35.4],
[0, 33.8, 18.0, -26.1],
[0, 33.8, 18.0, 35.4],
[0, -3.0, 5.25, 25.7],
[0, -3.0, 1.25, 25.7],
[0, -3.0, 1.95, 25.7],
[0, -3.0, -1.45, 25.7],
[1, 9.9, -12.775, -5.1814],
[1, -3.56, -9.45, -19.4],
[1, 23.0, 1.25, -0.3],
[1, -3.56, -3.95, -12.45],
[1, -3.56, -1.45, -12.45],
[1, 23.0, 5.25, -0.3],
[1, 19.0, 10.25, -10.0],
[1, 19.0, 6.25, -10.0],
[1, 2.0, 10.25, 7.0],
[1, 2.0, 6.25, 7.0],
[1, 23.0, 1.95, -0.3],
[1, 23.0, -1.45, -0.3],
[0, -2.9418, 0.25, 24.6519],
[1, 21.9519, 0.25, -0.2418],
[2, 9.8153, 0.25, 12.5153],
[3, -30.538, -17.3664, -19.9999],
[4, -13.3437, 1.5149, -26.15],
[3, -20.5137, 10.1557, -25.8],
[3, -22.5068, 7.9278, -27.15],
[5, 1.5625, -19.0708, -22.0],
[5, 1.5447, -20.2998, -5.885]];
const travel39 = [1.197784, 1.817719, 2.416504, 2.993927, 3.552551, 4.094086, 4.619812, 5.128876, 5.623413, 6.104919, 6.574249, 7.030121, 7.475098, 7.909821, 8.335144, 8.75, 9.155884, 9.554077, 9.945007, 10.327179];

annotation { "Feature Type Name" : "Passive cutter cycle" }
export const passiveCycle = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Cycle % (0 up, 25 down, 50 press, 100 up)" }
        isReal(definition.cycle, stages39);
        annotation { "Name" : "Hide duct section", "Default" : false }
        definition.omit is boolean;
    }
    {
        var groups = [[],[],[],[],[],[]];
        const items = evaluateQuery(context, qBodyType(qEverything(EntityType.BODY),BodyType.SOLID));
        for (var obj in items)
        {
            const box39 = evBox3d(context, {"topology":obj, "tight":true});
            const pos = (box39.maxCorner+box39.minCorner)/(2*millimeter);
            for (var p in points39)
            {
                if (norm(pos-vector(p[1],p[2],p[3])) < 0.27)
                {
                    groups[p[0]] = append(groups[p[0]],obj);
                    break;
                }
            }
        }
        const counts = [11,13,1,3,1,2];
        for (var j=1; j<6; j+=1)
            if (size(groups[j]) != counts[j])
                throw regenError("Use the original 39 bench. Check motion group " ~ j ~ " (" ~ size(groups[j]) ~ ").");

        // Bench faces the viewer. Negative Y is rearward in this display.
        const q = min(definition.cycle,100-definition.cycle);
        const x = max(0,21*(1-q/25));
        const h = min(11,x);
        const y = max(0,(q-25)*travel39[19]/25);
        if (h > 0.00001)
        {
            opTransform(context,id+"shuttle",{"bodies":qUnion(groups[1]),"transform":transform(vector(-h,0,h)*millimeter)});
            const end = vector(-3+4.1/sqrt(2),0.25,25.7-4.1/sqrt(2))*millimeter;
            const ax = line(end,vector(0,1,0));
            const spring = rotationAround(ax,-45*degree)*scaleNonuniformly(1,1,1-h/(26-8.2/sqrt(2)),end)*rotationAround(ax,45*degree);
            opTransform(context,id+"coil",{"bodies":qUnion(groups[2]),"transform":spring});
        }
        if (definition.omit)
            opDeleteBodies(context,id+"lip",{"entities":qUnion(groups[5])});
        if (x+y > 0.00001)
        {
            const shift = transform(vector(-x,-y,0)*millimeter);
            var theta=0;
            for (var j=0; j<19; j+=1)
                if (y > travel39[j])
                    theta=j+(y-travel39[j])/(travel39[j+1]-travel39[j]);
            const pivot = line(vector(-20.514,10.156,0)*millimeter,vector(0,0,1));
            opTransform(context,id+"tool",{"bodies":qUnion(groups[3]),"transform":shift});
            opTransform(context,id+"lever",{"bodies":qUnion(groups[4]),"transform":shift*rotationAround(pivot,theta*degree)});
            if (!definition.omit)
                opTransform(context,id+"duct",{"bodies":qUnion(groups[5]),"transform":shift});
        }
    });

// Separate feature for an instance of the same imported geometry, at the Trident datum.
// Never copy the bench post, toolhead, lever or duct sections into the main printer.
const mountTravel39 = { (millimeter) : [0, 0, 11] } as LengthBoundSpec;

annotation { "Feature Type Name" : "Install passive dock" }
export const mountSpringDock = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Pin drop (0 parked, 11 down)" }
        isLength(definition.drop, mountTravel39);
    }
    {
        var groups = [[], [], [], [], [], [], []];
        const solids = evaluateQuery(context, qBodyType(qEverything(EntityType.BODY), BodyType.SOLID));
        for (var part in solids)
        {
            const bb = evBox3d(context, {"topology" : part, "tight" : true});
            const ctr = (bb.minCorner + bb.maxCorner) / (2 * millimeter);
            if (bb.maxCorner[2] - bb.minCorner[2] > 100 * millimeter)
            {
                groups[6] = append(groups[6],part);
                continue;
            }
            for (var p in points39)
            {
                if (norm(ctr - vector(p[1],p[2],p[3])) < 0.27)
                {
                    const role = p[0];
                    groups[role] = append(groups[role],part);
                    break;
                }
            }
        }
        const required = [10,13,1,3,1,2,1];
        for (var j = 1; j < 7; j += 1)
            if (size(groups[j]) != required[j])
                throw regenError("Place after the original tab 39 import only. Check group " ~ j ~ ", count " ~ size(groups[j]) ~ ".");
        if (size(solids) != 31)
            throw regenError("Use the complete 31-part input.");
        opDeleteBodies(context,id+"refs",{"entities" : qUnion([qUnion(groups[3]),qUnion(groups[4]),qUnion(groups[5]),qUnion(groups[6])])});
        const h = 11 - definition.drop / millimeter;
        if (h > 0.00001)
        {
            opTransform(context,id+"shuttle",{"bodies":qUnion(groups[1]),"transform":transform(vector(-h,0,h)*millimeter)});
            const end = vector(-3+4.1/sqrt(2),0.25,25.7-4.1/sqrt(2))*millimeter;
            const ax = line(end,vector(0,1,0));
            const spring = rotationAround(ax,-45*degree)*scaleNonuniformly(1,1,1-h/(26-8.2/sqrt(2)),end)*rotationAround(ax,45*degree);
            opTransform(context,id+"coil",{"bodies":qUnion(groups[2]),"transform":spring});
        }
        const rot = rotationAround(line(vector(0,0,0)*millimeter,vector(0,0,1)),180*degree);
        const origin39 = transform(vector(-350,18,-93.809)*millimeter);
        opTransform(context,id+"postDatum",{"bodies":qBodyType(qEverything(EntityType.BODY),BodyType.SOLID),"transform":origin39*rot});
    });