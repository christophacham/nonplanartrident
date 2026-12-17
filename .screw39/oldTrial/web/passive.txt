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
[1, -3.56, -9.2, -17.575],
[1, 23.0, 1.25, -0.3],
[1, -3.56, -9.2, -10.4],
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
const travel39 = [0.947899, 1.56778, 2.166672, 2.744041, 3.302666, 3.844254, 4.369926, 4.878883, 5.373421, 5.854927, 6.324257, 6.780289, 7.225159, 7.659988, 8.085312, 8.500061, 8.905998, 9.304192, 9.694962, 10.07724];

annotation { "Feature Type Name" : "M3 screw option" }
export const screwCycle = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Show slide and screw only", "Default" : false }
        definition.detail is boolean;
        annotation { "Name" : "Explode screw and insert", "Default" : false }
        definition.explode is boolean;
        annotation { "Name" : "Cycle % (0 up, 25 down, 50 press, 100 up)" }
        isReal(definition.cycle, stages39);
        annotation { "Name" : "Hide duct section", "Default" : false }
        definition.omit is boolean;
    }
    {
        var groups = [[],[],[],[],[],[]];
        var slideOnly = [];
        var screwOnly = [];
        var insertOnly = [];
        const items = evaluateQuery(context, qBodyType(qEverything(EntityType.BODY),BodyType.SOLID));
        for (var obj in items)
        {
            const box39 = evBox3d(context, {"topology":obj, "tight":true});
            const pos = (box39.maxCorner+box39.minCorner)/(2*millimeter);
            for (var p in points39)
            {
                if (norm(pos-vector(p[1],p[2],p[3])) < 0.27)
                {
                    if (p[0] == 1 && p[1] == 9.9)
                        slideOnly = append(slideOnly,obj);
                    if (p[0] == 1 && p[1] == -3.56 && p[3] == -17.575)
                        screwOnly = append(screwOnly,obj);
                    if (p[0] == 1 && p[1] == -3.56 && p[3] == -10.4)
                        insertOnly = append(insertOnly,obj);
                    groups[p[0]] = append(groups[p[0]],obj);
                    break;
                }
            }
        }
        const counts = [11,12,1,3,1,2];
        for (var j=1; j<6; j+=1)
            if (size(groups[j]) != counts[j])
                throw regenError("Use the 39C screw bench. Check motion group " ~ j ~ " (" ~ size(groups[j]) ~ ").");

        if (definition.detail || definition.explode)
        {
            if (size(slideOnly) != 1 || size(screwOnly) != 1 || size(insertOnly) != 1)
                throw regenError("Expected the axial M3 slide, screw and insert.");
            const keep = qUnion([qUnion(slideOnly),qUnion(screwOnly),qUnion(insertOnly)]);
            opDeleteBodies(context,id+"removeTestRig",{"entities":qSubtraction(qBodyType(qEverything(EntityType.BODY),BodyType.SOLID),keep)});
            if (definition.explode)
            {
                opTransform(context,id+"liftInsert",{"bodies":qUnion(insertOnly),"transform":transform(vector(0,0,9)*millimeter)});
                opTransform(context,id+"liftScrew",{"bodies":qUnion(screwOnly),"transform":transform(vector(0,0,34)*millimeter)});
            }
            return;
        }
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