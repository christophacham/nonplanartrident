from pathlib import Path
import json
src=Path('web/passive.txt').read_text()
extra='''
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
            for (var p in points39)
            {
                if (norm(ctr - vector(p[1],p[2],p[3])) < 0.27)
                {
                    const role = p[0] == 0 && p[1] == 40 ? 6 : p[0];
                    groups[role] = append(groups[role],part);
                    break;
                }
            }
        }
        const required = [10,13,1,3,1,2,1];
        for (var j = 0; j < 7; j += 1)
            if (size(groups[j]) != required[j])
                throw regenError("Place after the original tab 39 import only. Check group " ~ j ~ ".");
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
    });'''
Path('mount39/web/installation.txt').write_text(src+'\n'+extra)
print(len(src),len(src+'\n'+extra))
