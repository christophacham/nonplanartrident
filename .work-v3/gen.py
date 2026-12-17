import json
from pathlib import Path
new,old=json.loads((Path(__import__('os').environ['OUT'])/'CAD/Placement.json').read_text())
def v(n):return 'vector('+','.join(map(str,n))+')'
ns=[];os=[]
for k,mode,name,col,p,e in new:
    tint=[round(i/255,4) for i in bytes.fromhex(col)]
    kind=['guide','slide','stud','rock'].index(mode)
    name=name.replace('V2 integral arm','One-piece arm').replace('HIWIN ','').replace('RS 144-3623 ball','M5 ball D16').replace('Wurth 970100581','M5 hex 10')
    ns.append(f'[{k}, {kind}, {v(p)}, {v(e)}, "{name}", {v(tint)}]')
for k,i,p,e in old:
    os.append(f'[{k}, {str(i)}, {v(p)}, {v(e)}]')
body='''
// Radial carrier replacement, after T-frame, cable guides and wiring.
// All nominal centers are in the level, zero-lift workspace frame in mm.
const priorSupports = [
    %s
];
const v3Modules = [
    %s
];

annotation { "Feature Type Name" : "Hybrid V3 - SA4 tilt" }
export const fitHybridV3 = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Highlight bearing mounts", "Default" : true }
        definition.highlight is boolean;
    }
    {
        const place = getVariable(context, "bedWirePose");
        const anchors = [vector(-315,70.8,-340), vector(-75,70.8,-340), vector(-195,275.8,-340)];
        var shift = [];
        var lift = [];
        var slide = [];
        for (var k = 0; k < 3; k += 1)
        {
            const p = anchors[k];
            const offset = (place * (p * millimeter)) / millimeter - p;
            const xy = vector(offset[0],offset[1],0);
            const direction = normalize(vector(-195,155.8,-340) - p);
            const value = dot(xy,direction);
            if (norm(xy - direction * value) > 0.05)
                throw regenError("Check radial alignment at station " ~ (k+1));
            if (value < -14.5 || value > 31.5)
                throw regenError("The V3 slide is outside the physical stops.");
            shift = append(shift,offset);
            lift = append(lift,vector(0,0,offset[2]));
            slide = append(slide,value);
        }
        const frame = coordSystem(place * (vector(0,0,0) * millimeter), place.linear * vector(1,0,0), place.linear * vector(0,0,1));
        var remove = [];
        var matchedOld = {};
        for (var item in evaluateQuery(context, qBodyType(qEverything(EntityType.BODY),BodyType.SOLID)))
        {
            const bb = evBox3d(context, {"topology":item, "tight":true});
            const pt = (bb.minCorner + bb.maxCorner)/(2*millimeter);
            const ext = (bb.maxCorner - bb.minCorner)/millimeter;
            if (pt[2] > -165 || pt[2] < -495) continue;
            var at = -1;
            for (var j = 0; j < size(priorSupports); j += 1)
            {
                const ref = priorSupports[j];
                if (ref[1]==2) continue;
                if (norm(pt - ref[2] - (ref[1]==1 ? shift[ref[0]] : lift[ref[0]])) < 0.18 && norm(ext - ref[3]) < 0.25)
                {
                    at = j;
                    break;
                }
            }
            if (at < 0)
            {
                const localPt = (inverse(place) * (pt * millimeter)) / millimeter;
                for (var j = 0; j < size(priorSupports); j += 1)
                {
                    const ref = priorSupports[j];
                    if (ref[1]!=2 || norm(localPt - ref[2]) > 6) continue;
                    const boxB = evBox3d(context, {"topology":item,"tight":true,"cSys":frame});
                    if (norm((boxB.minCorner+boxB.maxCorner)/(2*millimeter)-ref[2]) < 0.18 &&
                        norm((boxB.maxCorner-boxB.minCorner)/millimeter-ref[3]) < 0.25)
                    {
                        at = j;
                        break;
                    }
                }
            }
            if (at < 0) continue;
            if (matchedOld[at] == true) throw regenError("Duplicate V2 lift component " ~ at);
            matchedOld[at] = true;
            remove = append(remove,item);
        }
        if (size(remove) != 78)
        {
            var missing = "";
            for (var i=0;i<78;i+=1) if (matchedOld[i] != true) missing ~= " " ~ i;
            throw regenError("Check original lift. Missing references" ~ missing);
        }
        opDeleteBodies(context,id+"parkV2",{"entities":qUnion(remove)});
        var inst = newInstantiator(id+"newSupports");
        const source = addInstance(inst, Modules::build, {});
        instantiate(context,inst);
        const parts = evaluateQuery(context,qBodyType(source,BodyType.SOLID));
        if (size(parts)!=84) throw regenError("Expected 84 V3 bodies. Received " ~ size(parts));
        var groups = [[],[],[],[],[],[],[],[],[],[]];
        var used = {};
        const swap = getVariable(context,"swapColors");
        const main = getVariable(context, (swap==1 ? "accentRGB" : "mainRGB"));
        const accent = getVariable(context, (swap==1 ? "mainRGB" : "accentRGB"));
        for (var part in parts)
        {
            const bb = evBox3d(context,{"topology":part,"tight":true});
            const pt = (bb.minCorner+bb.maxCorner)/(2*millimeter);
            const ext = (bb.maxCorner-bb.minCorner)/millimeter;
            var at = -1;
            for (var j=0;j<size(v3Modules);j+=1)
            {
                if (norm(pt-v3Modules[j][2]) < 0.20 && norm(ext-v3Modules[j][3]) < 0.28)
                {
                    at = j;
                    break;
                }
            }
            if (at<0) throw regenError("No match at " ~ pt ~ " size " ~ ext);
            if (used[at]==true) throw regenError("Duplicate V3 body " ~ at);
            used[at]=true;
            const ref = v3Modules[at];
            const key = (ref[1]==2 ? 6 : ref[0] + (ref[1]==3 ? 7 : 3 * ref[1]));
            groups[key] = append(groups[key],part);
            setProperty(context,{"entities":part,"propertyType":PropertyType.NAME,"value":ref[4]});
            var rgb=ref[5];
            if (!definition.highlight && at %% 28 == 0) rgb=vector(main[0],main[1],main[2])/255;
            if (!definition.highlight && (at %% 28 == 7 || at %% 28 == 12)) rgb=vector(accent[0],accent[1],accent[2])/255;
            setProperty(context,{"entities":part,"propertyType":PropertyType.APPEARANCE,"value":color(rgb[0],rgb[1],rgb[2])});
        }
        for (var i=0;i<6;i+=1)
        {
            const delta=i<3 ? lift[i] : shift[i-3];
            if (norm(delta)>0.000001)
                opTransform(context,id+("station"~i),{"bodies":qUnion(groups[i]),"transform":transform(delta*millimeter)});
        }
        if (norm(shift[0])+norm(shift[1])+norm(shift[2])>0.000001)
            opTransform(context,id+"studs",{"bodies":qUnion(groups[6]),"transform":place});
        const normal = place.linear * vector(0,0,1);
        if (normal[2] < 0.866024) throw regenError("Outside the 30 degree design study.");
        var angles = [];
        var misalign = [];
        for (var i=0;i<3;i+=1)
        {
            const u = normalize(vector(-195,155.8,-340)-anchors[i]);
            const v = cross(vector(0,0,1), u);
            const a = atan2(dot(normal,u),normal[2]);
            const rot = rotationAround(line(anchors[i]*millimeter,v),a);
            angles = append(angles,a);
            misalign = append(misalign,angleBetween(rot.linear*u, place.linear*u));
            if (norm(shift[i])>0.000001 || abs(a)>0.000001*degree)
                opTransform(context,id+("swing"~i),{"bodies":qUnion(groups[7+i]),"transform":transform(shift[i]*millimeter)*rot});
        }
        setVariable(context,"v3RockerAngles",angles);
        setVariable(context,"v3ResidualAngles",misalign);
        setVariable(context,"v3SlideMM",slide);
    });
''' % (',\n    '.join(os),',\n    '.join(ns))
Path('hybrid.fs').write_text(body)
