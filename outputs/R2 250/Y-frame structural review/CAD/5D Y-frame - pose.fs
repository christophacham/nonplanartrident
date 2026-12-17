FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

// Bed-mounted radial guides. Input is the 5B STEP at its level datum.
// Group 0 bed, 1..3 vertical forks, 4..6 carriages, 7..9 rod ends.
// Values are in mm. Z changes relative to the three level carriages.
const supportsY = [
    [1,vector(-350.6328,52.87172,-349.52987),vector(98.53441,65.74345,42.94027)],
    [7,vector(-305.38674,78.28608,-358.0),vector(37.24917,30.31721,18.0)],
    [7,vector(-281.59889,95.15993,-358.0),vector(39.23133,31.60891,13.0)],
    [1,vector(-315.0,70.8,-358.0),vector(12.7,12.52353,12.7)],
    [1,vector(-315.03417,71.55176,-358.0),vector(28.23955,35.62491,10.0)],
    [1,vector(-323.95927,83.44838,-358.0),vector(10.10451,9.04585,8.0)],
    [1,vector(-311.8209,66.31187,-358.0),vector(8.50026,6.83421,9.0)],
    [4,vector(-285.99033,91.34852,-358.0),vector(13.94042,13.94042,10.0)],
    [7,vector(-290.31526,88.28502,-358.0),vector(8.50026,11.71335,14.0)],
    [1,vector(-318.1791,75.28813,-358.0),vector(8.50026,6.83421,9.0)],
    [4,vector(-274.64759,99.38296,-358.0),vector(13.94042,13.94042,10.0)],
    [7,vector(-270.32266,102.44645,-358.0),vector(8.50026,11.71335,14.0)],
    [4,vector(-280.31863,95.36597,-339.0),vector(42.87529,41.18544,10.0)],
    [4,vector(-280.31896,95.36574,-355.0),vector(38.30097,37.82495,22.0)],
    [4,vector(-280.65897,82.87036,-346.5),vector(5.5,5.5,11.0)],
    [4,vector(-292.21932,99.19085,-346.5),vector(5.5,5.5,11.0)],
    [4,vector(-268.4186,91.54062,-346.5),vector(5.5,5.5,11.0)],
    [4,vector(-279.97895,107.86111,-346.5),vector(5.5,5.5,11.0)],
    [2,vector(-39.3672,52.87172,-349.52987),vector(98.53441,65.74345,42.94027)],
    [8,vector(-84.61326,78.28608,-358.0),vector(37.24917,30.31721,18.0)],
    [8,vector(-108.40111,95.15993,-358.0),vector(39.23133,31.60891,13.0)],
    [2,vector(-75.0,70.8,-358.0),vector(12.7,12.52353,12.7)],
    [2,vector(-75.03417,70.04824,-358.0),vector(28.23955,35.62491,10.0)],
    [2,vector(-83.95927,58.15162,-358.0),vector(10.10451,9.04585,8.0)],
    [2,vector(-71.8209,75.28813,-358.0),vector(8.50026,6.83421,9.0)],
    [5,vector(-104.00967,91.34852,-358.0),vector(13.94042,13.94042,10.0)],
    [8,vector(-99.68474,88.28502,-358.0),vector(8.50026,11.71335,14.0)],
    [2,vector(-78.1791,66.31187,-358.0),vector(8.50026,6.83421,9.0)],
    [5,vector(-115.35241,99.38296,-358.0),vector(13.94042,13.94042,10.0)],
    [8,vector(-119.67734,102.44645,-358.0),vector(8.50026,11.71335,14.0)],
    [5,vector(-109.68137,95.36597,-339.0),vector(42.87529,41.18544,10.0)],
    [5,vector(-109.68104,95.36574,-355.0),vector(38.30097,37.82495,22.0)],
    [5,vector(-97.78068,99.19085,-346.5),vector(5.5,5.5,11.0)],
    [5,vector(-109.34103,82.87036,-346.5),vector(5.5,5.5,11.0)],
    [5,vector(-110.02105,107.86111,-346.5),vector(5.5,5.5,11.0)],
    [5,vector(-121.5814,91.54062,-346.5),vector(5.5,5.5,11.0)],
    [3,vector(-202.32559,319.55,-348.7),vector(55.54882,142.5,44.6)],
    [9,vector(-195.0,245.3,-358.0),vector(13.0,39.0,18.0)],
    [9,vector(-195.0,216.05,-358.0),vector(13.0,41.5,13.0)],
    [3,vector(-195.0,255.8,-358.0),vector(9.0,12.7,12.7)],
    [3,vector(-193.25,255.8,-358.0),vector(38.5,10.0,10.0)],
    [3,vector(-179.5,255.8,-358.0),vector(5.0,9.2376,8.0)],
    [3,vector(-200.5,255.8,-358.0),vector(2.0,9.0,9.0)],
    [6,vector(-195.0,220.25,-358.0),vector(10.0,10.0,10.0)],
    [9,vector(-195.0,225.55,-358.0),vector(14.0,0.5,14.0)],
    [3,vector(-189.5,255.8,-358.0),vector(2.0,9.0,9.0)],
    [6,vector(-195.0,206.35,-358.0),vector(10.0,10.0,10.0)],
    [9,vector(-195.0,201.05,-358.0),vector(14.0,0.5,14.0)],
    [6,vector(-195.0,213.2996,-339.0),vector(27.0,35.68837,10.0)],
    [6,vector(-195.0,213.3,-355.0),vector(28.0,30.0,22.0)],
    [6,vector(-205.0,220.8,-346.5),vector(5.5,5.5,11.0)],
    [6,vector(-185.0,220.8,-346.5),vector(5.5,5.5,11.0)],
    [6,vector(-205.0,205.8,-346.5),vector(5.5,5.5,11.0)],
    [6,vector(-185.0,205.8,-346.5),vector(5.5,5.5,11.0)],
    [1,vector(-349.8685,36.0,-371.825),vector(5.6,5.6,9.65)],
    [3,vector(-203.1315,358.0,-371.825),vector(5.6,5.6,9.65)],
    [2,vector(-0.0003,15.85,-332.0),vector(20.0,7.7,4.1)],
    [2,vector(-23.8685,36.0,-369.0),vector(4.4,4.4,4.0)],
    [1,vector(-390.0003,15.85,-368.5),vector(20.0,7.7,0.9)],
    [3,vector(-210.8503,390.0,-368.5),vector(7.7,20.0,0.9)],
    [1,vector(-397.5,22.825,-341.0),vector(5.6,11.65,5.6)],
    [3,vector(-217.8253,397.5,-341.0),vector(11.65,5.6,5.6)],
    [2,vector(7.5,22.825,-357.0),vector(5.6,11.65,5.6)],
    [1,vector(-349.8685,36.0,-369.0),vector(4.4,4.4,4.0)],
    [3,vector(-203.1315,358.0,-369.0),vector(4.4,4.4,4.0)],
    [2,vector(-0.0003,15.85,-329.5),vector(20.0,7.7,0.9)],
    [2,vector(-40.1315,36.0,-371.825),vector(5.6,5.6,9.65)],
    [1,vector(-390.0003,15.85,-332.0),vector(20.0,7.7,4.1)],
    [3,vector(-212.91729,384.26127,-368.69145),vector(2.60309,2.60309,1.2829)],
    [2,vector(5.73843,17.91699,-368.69145),vector(2.60309,2.60309,1.2829)],
    [1,vector(-390.0003,15.85,-366.0),vector(20.0,7.7,4.1)],
    [3,vector(-227.0003,382.5,-341.0),vector(10.0,5.5,5.5)],
    [1,vector(-358.0,27.8685,-371.825),vector(5.6,5.6,9.65)],
    [1,vector(-382.5,22.825,-357.0),vector(5.6,11.65,5.6)],
    [3,vector(-225.3253,382.5,-357.0),vector(26.65,5.6,5.6)],
    [3,vector(-211.0003,390.0,-349.0),vector(8.0,20.0,29.9)],
    [2,vector(-32.0,27.8685,-369.0),vector(4.4,4.4,4.0)],
    [2,vector(7.5,22.825,-341.0),vector(5.6,11.65,5.6)],
    [3,vector(-227.0003,382.5,-357.0),vector(10.0,5.5,5.5)],
    [3,vector(-212.91729,395.73873,-329.30855),vector(2.60309,2.60309,1.2829)],
    [1,vector(-366.1315,36.0,-371.825),vector(5.6,5.6,9.65)],
    [3,vector(-195.0,366.1315,-371.825),vector(5.6,5.6,9.65)],
    [2,vector(5.73843,17.91699,-329.30855),vector(2.60309,2.60309,1.2829)],
    [2,vector(-40.1315,36.0,-369.0),vector(4.4,4.4,4.0)],
    [1,vector(-390.0003,15.85,-329.5),vector(20.0,7.7,0.9)],
    [3,vector(-212.91729,395.73873,-368.69145),vector(2.60309,2.60309,1.2829)],
    [3,vector(-186.8685,358.0,-371.825),vector(5.6,5.6,9.65)],
    [2,vector(-5.73903,17.91699,-368.69145),vector(2.60309,2.60309,1.2829)],
    [1,vector(-395.73903,17.91699,-368.69145),vector(2.60309,2.60309,1.2829)],
    [3,vector(-210.8503,390.0,-329.5),vector(7.7,20.0,0.9)],
    [1,vector(-384.26157,17.91699,-329.30855),vector(2.60309,2.60309,1.2829)],
    [1,vector(-358.0,44.1315,-371.825),vector(5.6,5.6,9.65)],
    [1,vector(-382.5,22.825,-341.0),vector(5.6,11.65,5.6)],
    [3,vector(-195.0,349.8685,-371.825),vector(5.6,5.6,9.65)],
    [3,vector(-210.8503,390.0,-332.0),vector(7.7,20.0,4.1)],
    [2,vector(-31.99968,36.00006,-368.75),vector(22.0,22.0,15.5)],
    [2,vector(-32.0,44.1315,-369.0),vector(4.4,4.4,4.0)],
    [2,vector(-0.0003,16.0,-349.0),vector(20.0,8.0,29.9)],
    [1,vector(-358.0,27.8685,-369.0),vector(4.4,4.4,4.0)],
    [3,vector(-225.3253,382.5,-341.0),vector(26.65,5.6,5.6)],
    [2,vector(-7.5,22.825,-357.0),vector(5.6,11.65,5.6)],
    [1,vector(-366.1315,36.0,-369.0),vector(4.4,4.4,4.0)],
    [3,vector(-195.0,366.1315,-369.0),vector(4.4,4.4,4.0)],
    [2,vector(-5.73903,17.91699,-329.30855),vector(2.60309,2.60309,1.2829)],
    [2,vector(-32.0,44.1315,-371.825),vector(5.6,5.6,9.65)],
    [1,vector(-395.73903,17.91699,-329.30855),vector(2.60309,2.60309,1.2829)],
    [3,vector(-195.0,357.99974,-368.75),vector(22.0,22.0,15.5)],
    [3,vector(-186.8685,358.0,-369.0),vector(4.4,4.4,4.0)],
    [2,vector(-0.0003,15.85,-368.5),vector(20.0,7.7,0.9)],
    [2,vector(-23.8685,36.0,-371.825),vector(5.6,5.6,9.65)],
    [1,vector(-384.26157,17.91699,-368.69145),vector(2.60309,2.60309,1.2829)],
    [3,vector(-210.8503,390.0,-366.0),vector(7.7,20.0,4.1)],
    [1,vector(-358.00003,35.99989,-368.75),vector(22.0,22.0,15.5)],
    [1,vector(-358.0,44.1315,-369.0),vector(4.4,4.4,4.0)],
    [1,vector(-390.0003,16.0,-349.0),vector(20.0,8.0,29.9)],
    [3,vector(-195.0,349.8685,-369.0),vector(4.4,4.4,4.0)],
    [3,vector(-212.91729,384.26127,-329.30855),vector(2.60309,2.60309,1.2829)],
    [2,vector(-32.0,27.8685,-371.825),vector(5.6,5.6,9.65)],
    [2,vector(-0.0003,15.85,-366.0),vector(20.0,7.7,4.1)],
    [1,vector(-397.5,22.825,-357.0),vector(5.6,11.65,5.6)],
    [3,vector(-217.8253,397.5,-357.0),vector(11.65,5.6,5.6)],
    [2,vector(-7.5,22.825,-341.0),vector(5.6,11.65,5.6)]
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
            if ((i == 2 && (slide < -48 || slide > 15)) || (i != 2 && (slide < -37.5 || slide > 25.5))) throw regenError("Y-frame carrier reached a stop.");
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
        if (size(solids)!=250) throw regenError("Y-frame expects the 250 bodies of the level import.");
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
