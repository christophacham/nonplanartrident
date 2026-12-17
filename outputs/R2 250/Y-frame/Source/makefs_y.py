from pathlib import Path
import json,os
src=Path(os.environ['OUT'])/'CAD'
a=json.loads((src/'Level bodies.json').read_text())
def vec(v):return 'vector('+','.join(map(str,v))+')'
items=[f'[{1+k+3*["z","block","eye"].index(m)},{vec(p)},{vec(e)}]' for i,n,c,m,k,p,e in a if m!='bed']
s='''FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

// Bed-mounted radial guides. Input is the 5B STEP at its level datum.
// Group 0 bed, 1..3 vertical forks, 4..6 carriages, 7..9 rod ends.
// Values are in mm. Z changes relative to the three level carriages.
const supportsY = [
    '''+',\n    '.join(items)+'''
];

annotation { "Feature Type Name" : "Y-frame pose", "Feature Name Template" : "Y-frame tilt #tilt at #azimuth, lift #lift" }
export const poseRailY = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Bed tilt" }
        isAngle(definition.tilt, { (degree) : [0,20,30] } as AngleBoundSpec);
        annotation { "Name" : "Downhill from +X" }
        isAngle(definition.azimuth, { (degree) : [0,5,360] } as AngleBoundSpec);
        annotation { "Name" : "Centre lift" }
        isLength(definition.lift, { (millimeter) : [-110,0,90] } as LengthBoundSpec);
    }
    {
        const z = vector(0,0,1);
        const normalLine = line(vector(0,0,0)*millimeter,z);
        const o = vector(-195,155.8,-358);
        const pins = [vector(-315,70.8,-358), vector(-75,70.8,-358), vector(-195,255.8,-358)];
        const u = cos(definition.azimuth);
        const v = sin(definition.azimuth);
        const d = 1 / cos(definition.tilt) - 1;
        const xx = 1+d*u*u;
        const yy = 1+d*v*v;
        const xy = d*u*v;
        const k = 185*85/120;
        const psi = atan2((k-120)*xy,120*xx+k*yy);
        const a = cos(psi);
        const b = sin(psi);
        const drift = vector(-100*(a*xy-b*yy),85*(b*xy+a*yy-a*xx+b*xy),0);
        const rot = rotationAround(line(vector(0,0,0)*millimeter,vector(-v,u,0)),definition.tilt).linear * rotationAround(normalLine,-psi).linear;
        const offset = o+z*(definition.lift/millimeter)-rot*(o+drift);
        const bed = transform(rot,offset*millimeter);
        var tforms = [bed];
        var blocks = [];
        var rods = [];
        var heights = [];
        var travels = [];
        var residual = [];
        var rolls = [];
        for (var i=0;i<3;i+=1)
        {
            const p = pins[i];
            const r = p-o;
            const x = normalize(o-p);
            const y = cross(z,x);
            const dp = vector((a*xx-b*xy-1)*r[0]+(a*xy-b*yy)*r[1],(b*xx+a*xy)*r[0]+(b*xy+a*yy-1)*r[1],0)+drift;
            const slide = dot(dp,x);
            const change = rot*(p+slide*x)+offset-p;
            if (norm(change-z*change[2]) > 0.001) throw regenError("Y-frame loop closure failed.");
            if (slide < -35.7 || slide > 16.7) throw regenError("Y-frame carrier reached a stop.");
            if (change[2] < -110.001 || change[2] > 90.001) throw regenError("Outside Z stroke at support " ~ (i+1) ~ ". Change centre lift.");
            const f = rot*x;
            const q = rot*y;
            const yh = normalize(y-f*dot(f,y));
            const twist = atan2(dot(f,cross(q,yh)),dot(q,yh));
            const eyeR = rotationAround(line(vector(0,0,0)*millimeter,f),twist).linear*rot;
            tforms=append(tforms,transform(change*millimeter));
            blocks=append(blocks,transform(rot,(p+change-rot*p)*millimeter));
            rods=append(rods,transform(eyeR,(p+change-eyeR*p)*millimeter));
            heights=append(heights,change[2]*millimeter);
            travels=append(travels,slide*millimeter);
            residual=append(residual,angleBetween(y,yh));
            rolls=append(rolls,twist);
        }
        var high = -1000;
        for (var x in [-322,-68]) for (var y in [28.8,282.8])
        {
            const corner = rot*vector(x,y,-278.4)+offset;
            high = max(high,corner[2]);
        }
        if (high > -172) throw regenError("Sheet exceeds conservative beam height. Reduce lift or tilt.");
        for (var t in blocks) tforms=append(tforms,t);
        for (var t in rods) tforms=append(tforms,t);
        var groups=[[],[],[],[],[],[],[],[],[],[]];
        var used={};
        const solids = evaluateQuery(context,qBodyType(qEverything(EntityType.BODY),BodyType.SOLID));
        if (size(solids)!=268) throw regenError("Y-frame expects the 268 bodies of the level import.");
        var found=0;
        for (var part in solids)
        {
            const bb = evBox3d(context,{"topology":part,"tight":true});
            const mid = (bb.minCorner+bb.maxCorner)/(2*millimeter);
            const extent = (bb.maxCorner-bb.minCorner)/millimeter;
            var g=0;
            if (mid[2] < -320)
            {
                for (var j=0;j<size(supportsY);j+=1)
                {
                    const ref=supportsY[j];
                    if (norm(mid-ref[1])<0.15 && norm(extent-ref[2])<0.19)
                    {
                        if (used[j]==true) throw regenError("Y-frame ambiguous part " ~ j);
                        used[j]=true;
                        found+=1;
                        g=ref[0];
                        break;
                    }
                }
            }
            groups[g]=append(groups[g],part);
        }
        if (found!=size(supportsY))
        {
            var missing="";
            for (var j=0;j<size(supportsY);j+=1) if (used[j]!=true) missing~=" "~j;
            throw regenError("Missing Y-frame reference"~missing);
        }
        if (definition.tilt>0*degree || abs(definition.lift)>0*millimeter)
        {
            for(var i=0;i<10;i+=1)
            {
                if (i>0 && i<4 && abs(heights[i-1])<0.000001*millimeter) continue;
                opTransform(context,id+("group"~i),{"bodies":qUnion(groups[i]),"transform":tforms[i]});
            }
        }
        setVariable(context,"yFrameZ",heights);
        setVariable(context,"yFrameSlide",travels);
        setVariable(context,"yFrameEye",residual);
        setVariable(context,"yFrameRoll",rolls);
        setVariable(context,"yFrameHighCorner",high*millimeter);
    });
'''
Path('hybrid.fs').write_text(s)
print(len(items),[n for i,n,c,m,k,p,e in a if m!='bed' and p[2]>=-320])
