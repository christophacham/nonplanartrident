
// Reuse only the existing 3D strap hardware. No cable comes from the previous reference.
annotation { "Feature Type Name" : "R2 existing ties" }
export const useRestraints = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
    }
    {
        const rows = [
            TIE_ARRAY
        ];
        const source = Ties::build();
        var queries = [];
        for (var row in rows)
            queries = append(queries, qContainsPoint(qAllSolidBodies(), xyz(row[1])));
        const found = opMergeContexts(context,id + "reference",{"contextFrom" : source,"trackThroughMerge" : queries});
        var keep = [];
        for (var j, parts in found)
        {
            if (size(parts) != 1)
                throw regenError("Check the original tie at " ~ rows[j][0]);
            keep = append(keep, parts[0]);
            mark(context,parts[0],rows[j][0] ~ "  " ~ rows[j][2],color(0.52,0.60,0.67));
        }
        const discard = qSubtraction(qCreatedBy(id + "reference",EntityType.BODY),qUnion(keep));
        if (!isQueryEmpty(context,discard))
            opDeleteBodies(context,id + "discard",{"entities" : discard});
    });

function caseBody(context is Context, id is Id, lo is array, hi is array, desc is string, rgb is Color)
{
    fCuboid(context,id + "housing",{"corner1" : xyz(lo), "corner2" : xyz(hi)});
    const piece = qCreatedBy(id + "housing", EntityType.BODY);
    mark(context, piece, desc, rgb);
}

annotation { "Feature Type Name" : "R2 connector shells" }
export const portShapes = defineFeature(function(context is Context, id is Id, definition is map)
    precondition {}
    {
        const parts = [
            PLUG_ARRAY
        ];
        for (var j, part in parts)
            caseBody(context,id + j,part[1],part[2],"Plug envelope  " ~ part[0],color(0.28,0.33,0.40));
    });

// Gold bodies mark interfaces without verified production hardware.
// Their ports locate wires. Do not use them as purchase specifications.
annotation { "Feature Type Name" : "R2 missing hardware" }
export const mockHardware = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Highlight mockups", "Default" : true }
        definition.highlight is boolean;
    }
    {
        const parts = [
            MOCK_ARRAY
        ];
        const tone = definition.highlight ? color(1,0.55,0.055) : color(0.34,0.38,0.41);
        for (var part in parts)
        {
            const key = part[0];
            const a = part[2];
            const b = part[3];
            const baseId = id + key;
            caseBody(context,baseId + "base",a,b,"MOCK  " ~ key ~ "  " ~ part[1],tone);
            const solid = qCreatedBy(baseId + "base",EntityType.BODY);
            if (key == "J4")
            {
                var drill = [];
                var ix = 0;
                for (var x in [-56.75,-15.75])
                {
                    for (var y in [76.65,110.65])
                    {
                        const bit = baseId + "bit" + ix;
                        fCylinder(context,bit,{"bottomCenter" : vector(x,y,-539)*millimeter, "topCenter" : vector(x,y,-536)*millimeter, "radius" : 1.78*millimeter});
                        drill = append(drill,qCreatedBy(bit,EntityType.BODY));
                        ix += 1;
                    }
                }
                opBoolean(context,baseId + "seats",{"tools" : qUnion(drill), "targets" : solid, "operationType" : BooleanOperationType.SUBTRACTION});
            }
            if (key != "J6" && key != "J7")
            {
                const sideEdges = qParallelEdges(qOwnedByBody(solid,EntityType.EDGE),vector(0,0,1));
                opFillet(context,baseId + "edges",{"entities" : sideEdges,"radius" : 0.65*millimeter});
            }
            if (key == "J1" || key == "J2" || key == "J3" || key == "J4" || key == "J5L" || key == "J5N" || key == "J5P")
            {
                const m = (a[1]+b[1])/2;
                const x = (a[0]+b[0])/2;
                const width = key == "J4" ? 11 : (b[0]-a[0])*0.32;
                const height = key == "J4" ? 8 : (b[1]-a[1])*0.30;
                caseBody(context,baseId + "panel",[x-width,m-height,a[2]-0.75],[x+width,m+height,a[2]],"MOCK  " ~ key ~ "  ID panel",color(0.15,0.18,0.22));
                for (var n in [1,2,3])
                {
                    if (key == "J5L" && n>1 || key == "J5N" && n>2)
                        continue;
                    const yc = m + (n-2)*(height*0.56);
                    caseBody(context,baseId + "bar" + n,[x-width*0.67,yc-0.48,a[2]-1.05],[x+width*0.67,yc+0.48,a[2]-0.75],"MOCK  " ~ key ~ "  mark " ~ n,tone);
                }
            }
        }
    });
