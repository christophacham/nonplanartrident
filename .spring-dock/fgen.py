from pathlib import Path
import json,csv
out=Path('../outputs/R2 250/Spring return Crossbow')
data=json.load(open('dims.json'));y=[round(float(r[2]),6)for r in list(csv.reader(open('press.csv')))[3:]][::4]
assert len(y)==20
f='''FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

const stages39 = { (unitless) : [0, 25, 100] } as RealBoundSpec;
const points39 = [$$];
const travel39 = %%;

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
    });'''.replace('$$',',\n'.join(str(e) for e in data)).replace('%%',str(y))
print([len([p for p in data if p[0]==i])for i in range(6)],len(f),y)
Path('web').mkdir(exist_ok=True);Path('web/passive.txt').write_text(f)
(out/'Source').mkdir(exist_ok=True);(out/'Source'/'39A Passive cutter cycle.fs').write_text(f)
