import os
from pathlib import Path
ref=Path('../.work-hybrid-main/makefs.py').read_text()
s=ref.replace("Path('geometry.json')","(Path(__import__('os').environ['OUT'])/'CAD/Placement.json')").replace("'slide','stud'","'slide','stud','rock'").replace('str(i>=9).lower()','str(i)').replace("v2Stock","priorSupports").replace("v2Modules","v3Modules")
s=s.replace('Hybrid V2 radial lift','Hybrid V3 - SA4 tilt').replace('fitHybridV2','fitHybridV3').replace('Highlight socket and clamp','Highlight bearing mounts').replace('if (ref[1])','if (ref[1]==2)').replace('if (!ref[1] ||','if (ref[1]!=2 ||').replace('pt - ref[2] - lift[ref[0]]','pt - ref[2] - (ref[1]==1 ? shift[ref[0]] : lift[ref[0]])')
s=s.replace('!= 33','!= 78').replace('i<33','i<78').replace('parkMagnetic','parkV2').replace('!=63','!=84').replace('63 V2','84 V3').replace('magnetic lift','V2 lift').replace('Duplicate V2 body','Duplicate V3 body').replace('The V2 slide','The V3 slide').replace('[],[],[],[],[],[],[]','[],[],[],[],[],[],[],[],[],[]').replace('ref[0] + 3 * ref[1]','ref[0] + (ref[1]==3 ? 7 : 3 * ref[1])')
s=s.replace('at %% 21 == 0','!definition.highlight && at %% 28 == 0').replace('at %% 21 == 11 || at %% 21 == 12','at %% 28 == 7 || at %% 28 == 12').replace('hybridSlideMM','v3SlideMM')
s=s.replace('        setVariable(context,"v3SlideMM",slide);','''        const normal = place.linear * vector(0,0,1);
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
        setVariable(context,"v3SlideMM",slide);''')
s=s.replace("title =","title =")
Path('gen.py').write_text(s)
