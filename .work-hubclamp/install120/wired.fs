FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

// Bed-mounted radial guides. Input is the 5M STEP at its level datum.
// Group 0 bed, 1..3 vertical forks, 4..6 carriages, 7..9 rod ends.
// Values are in mm. Z changes relative to the three level carriages.
const supportsY = [
    [7,vector(-304.99371,77.53493,-358.0),vector(38.44895,27.78846,18.0)],
    [7,vector(-279.74149,92.1543,-358.0),vector(40.58205,28.85972,13.0)],
    [4,vector(-284.2128,88.575,-358.0),vector(13.66025,13.66025,10.0)],
    [7,vector(-288.80273,85.925,-358.0),vector(7.43301,12.37436,14.0)],
    [4,vector(-272.17504,95.525,-358.0),vector(13.66025,13.66025,10.0)],
    [7,vector(-267.58511,98.175,-358.0),vector(7.43301,12.37436,14.0)],
    [4,vector(-278.19357,92.0502,-339.0),vector(42.48506,39.88628,10.0)],
    [4,vector(-278.19392,92.05,-355.0),vector(37.78461,37.05256,22.0)],
    [4,vector(-279.68911,79.63975,-346.5),vector(5.5,5.5,11.0)],
    [4,vector(-289.68911,96.96025,-346.5),vector(5.5,5.5,11.0)],
    [4,vector(-266.69873,87.13975,-346.5),vector(5.5,5.5,11.0)],
    [4,vector(-276.69873,104.46025,-346.5),vector(5.5,5.5,11.0)],
    [8,vector(-85.00629,77.53493,-358.0),vector(38.44895,27.78846,18.0)],
    [8,vector(-110.25851,92.1543,-358.0),vector(40.58205,28.85972,13.0)],
    [5,vector(-105.7872,88.575,-358.0),vector(13.66025,13.66025,10.0)],
    [8,vector(-101.19727,85.925,-358.0),vector(7.43301,12.37436,14.0)],
    [5,vector(-117.82496,95.525,-358.0),vector(13.66025,13.66025,10.0)],
    [8,vector(-122.41489,98.175,-358.0),vector(7.43301,12.37436,14.0)],
    [5,vector(-111.80643,92.0502,-339.0),vector(42.48506,39.88628,10.0)],
    [5,vector(-111.80608,92.05,-355.0),vector(37.78461,37.05256,22.0)],
    [5,vector(-100.31089,96.96025,-346.5),vector(5.5,5.5,11.0)],
    [5,vector(-110.31089,79.63975,-346.5),vector(5.5,5.5,11.0)],
    [5,vector(-113.30127,104.46025,-346.5),vector(5.5,5.5,11.0)],
    [5,vector(-123.30127,87.13975,-346.5),vector(5.5,5.5,11.0)],
    [9,vector(-195.0,245.3,-358.0),vector(13.0,39.0,18.0)],
    [9,vector(-195.0,216.05,-358.0),vector(13.0,41.5,13.0)],
    [6,vector(-195.0,220.25,-358.0),vector(10.0,10.0,10.0)],
    [9,vector(-195.0,225.55,-358.0),vector(14.0,0.5,14.0)],
    [6,vector(-195.0,206.35,-358.0),vector(10.0,10.0,10.0)],
    [9,vector(-195.0,201.05,-358.0),vector(14.0,0.5,14.0)],
    [6,vector(-195.0,213.2996,-339.0),vector(27.0,35.68837,10.0)],
    [6,vector(-195.0,213.3,-355.0),vector(28.0,30.0,22.0)],
    [6,vector(-205.0,220.8,-346.5),vector(5.5,5.5,11.0)],
    [6,vector(-185.0,220.8,-346.5),vector(5.5,5.5,11.0)],
    [6,vector(-205.0,205.8,-346.5),vector(5.5,5.5,11.0)],
    [6,vector(-185.0,205.8,-346.5),vector(5.5,5.5,11.0)],
    [1,vector(-350.85641,52.8629,-349.53),vector(98.08718,65.7258,42.94)],
    [1,vector(-315.0,70.8,-358.0),vector(12.7,12.27446,12.7)],
    [1,vector(-314.82698,71.73054,-358.0),vector(25.62421,36.98198,10.0)],
    [1,vector(-322.75,84.22339,-358.0),vector(10.22,8.62561,8.0)],
    [1,vector(-312.25,66.03686,-358.0),vector(8.79423,6.23205,9.0)],
    [1,vector(-317.75,75.56314,-358.0),vector(8.79423,6.23205,9.0)],
    [2,vector(-39.14359,52.8629,-349.53),vector(98.08718,65.7258,42.94)],
    [2,vector(-75.0,70.8,-358.0),vector(12.7,12.27446,12.7)],
    [2,vector(-74.82698,69.86946,-358.0),vector(25.62421,36.98198,10.0)],
    [2,vector(-82.75,57.37661,-358.0),vector(10.22,8.62561,8.0)],
    [2,vector(-72.25,75.56314,-358.0),vector(8.79423,6.23205,9.0)],
    [2,vector(-77.75,66.03686,-358.0),vector(8.79423,6.23205,9.0)],
    [3,vector(-202.33189,324.625,-351.2),vector(55.53622,154.15,49.6)],
    [3,vector(-195.0,255.8,-358.0),vector(9.0,12.7,12.7)],
    [3,vector(-193.25,255.8,-358.0),vector(38.5,10.0,10.0)],
    [3,vector(-179.5,255.8,-358.0),vector(5.0,9.2376,8.0)],
    [3,vector(-200.5,255.8,-358.0),vector(2.0,9.0,9.0)],
    [3,vector(-189.5,255.8,-358.0),vector(2.0,9.0,9.0)],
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
    [1,vector(-358.0,27.8685,-371.825),vector(5.6,5.6,9.65)],
    [1,vector(-382.5,22.825,-357.0),vector(5.6,11.65,5.6)],
    [3,vector(-217.8253,382.5,-357.0),vector(11.65,5.6,5.6)],
    [3,vector(-211.0003,390.0,-349.0),vector(8.0,20.0,29.9)],
    [2,vector(-32.0,27.8685,-369.0),vector(4.4,4.4,4.0)],
    [2,vector(7.5,22.825,-341.0),vector(5.6,11.65,5.6)],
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
    [3,vector(-217.8253,382.5,-341.0),vector(11.65,5.6,5.6)],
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
    [2,vector(-7.5,22.825,-341.0),vector(5.6,11.65,5.6)],
    [3,vector(-215.0005,325.29648,-372.99649),vector(21.83917,4.85975,18.59299)]
];

annotation { "Feature Type Name" : "Y 120 pose", "Feature Name Template" : "Y 120 tilt #tilt at #azimuth, lift #lift" }
export const pose120 = defineFeature(function(context is Context, id is Id, definition is map)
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
        const o = vector(-195,140.0820323027551,-358);
        const pins = [vector(-315,70.8,-358), vector(-75,70.8,-358), vector(-195,255.8,-358)];
        const u = cos(definition.azimuth);
        const v = sin(definition.azimuth);
        const d = 1 / cos(definition.tilt) - 1;
        const xx = 1+d*u*u;
        const yy = 1+d*v*v;
        const xy = d*u*v;
        const k = 185*69.2820323027551/120;
        const psi = atan2((k-120)*xy,120*xx+k*yy);
        const a = cos(psi);
        const b = sin(psi);
        const drift = vector(-115.7179676972449*(a*xy-b*yy),69.2820323027551*(b*xy+a*yy-a*xx+b*xy),0);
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
        if (size(solids)!=249) throw regenError("Y-frame expects the 249 bodies of the level import.");
        var leadBodies=[];
        const leadPoints=[vector(-211.32048,254.10509,-296.27501),vector(-219.7982,272.03548,-296.89994),vector(-201.6042,265.87512,-289.37449),vector(-206.11176,259.21035,-296.27482)];
        var found=0;
        for (var part in solids)
        {
            const bb = evBox3d(context,{"topology":part,"tight":true});
            const mid = (bb.minCorner+bb.maxCorner)/(2*millimeter);
            const extent = (bb.maxCorner-bb.minCorner)/millimeter;
            if (mid[2]>-305 && mid[2]<-280)
                for (var c in leadPoints)
                    if (norm(mid-c)<0.14) leadBodies=append(leadBodies,part);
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
        setVariable(context,"bedWirePose",bed);
        setVariable(context,"yImportedLeads",qUnion(leadBodies));
        setVariable(context,"yFrameZ",heights);
        setVariable(context,"yFrameSlide",travels);
        setVariable(context,"yFrameEye",residual);
        setVariable(context,"yFrameRoll",rolls);
        setVariable(context,"yFrameHighCorner",high*millimeter);
    });

function yBezier(a,b,c,d,t)
{
    const s=1-t;
    return a*s*s*s+b*(3*t*s*s)+c*(3*t*t*s)+d*t*t*t;
}

// Two cubic spans feed the tie slot on the moving rear fork.
// Fit the free lead to 141 mm. The rear bend takes up half the lift.
function ySpan(a,u,b,d,count)
{
    const w=vector(0,b[1]-a[1],b[2]-a[2]);
    const k=(norm(w)-80)/40;
    const dx=(b[0]-a[0])/40;
    const mid=(a+b)/2+vector(-d,-1.017+1.108*k,-15.334+19.936*k+10.54*u[2]);
    const t=normalize(w)*(20+2*k)+vector(5.665-7.211*k+7.134*dx,-24.066+3.945*k,-8.137-3.067*k);
    const p=a+u*(25.894+1.276*k+3.017*u[2]);
    const q=b-normalize(vector(-0.095,1,0))*(19.244+4.493*k+16.242*dx);
    var path=[];
    for(var i=0;i<=count;i+=1) path=append(path,yBezier(a,p,mid-t,mid,i/count));
    for(var i=1;i<=count;i+=1) path=append(path,yBezier(mid,mid+t,q,b,i/count));
    return path;
}
function yReturn(a,u,h)
{
    const b=vector(-220.37629537,324.62643194,-375.5+h);
    var lo=0;
    var hi=100;
    for(var pass=0;pass<14;pass+=1)
    {
        const test=ySpan(a,u,b,(lo+hi)/2,24);
        var l=0;
        for(var j=1;j<size(test);j+=1) l+=norm(test[j]-test[j-1]);
        if(l<141) lo=(lo+hi)/2; else hi=(lo+hi)/2;
    }
    var p=ySpan(a,u,b,(lo+hi)/2,24);
    const tail=vector(-248,364.05,h-344);
    for(var i=1;i<=20;i+=1)
        p=append(p,yBezier(b,b+normalize(vector(-0.095,1,0))*19,tail-vector(0,0,25),tail,i/20));
    const crown=-295.25+h/2;
    const n=ceil((crown+344-h)/5);
    for(var i=1;i<n;i+=1)
        p=append(p,vector(-248,364.05,h-344+(crown+344-h)*i/n));
    for(var i=0;i<=24;i+=1)
    {
        const t=180*degree*i/24;
        p=append(p,vector(-276.5+28.5*cos(t),364.05,crown+28.5*sin(t)));
    }
    const n2=ceil((crown+418)/5);
    for(var i=1;i<n2;i+=1)
        p=append(p,vector(-305,364.05,crown+(-418-crown)*i/n2));
    for(var i=0;i<=16;i+=1)
        p=append(p,yBezier(vector(-305,364.05,-418),vector(-305,364.05,-448),vector(-269.95,373.3,-456),vector(-269.95,373.3,-488),i/16));
    for(var height in [-496,-505,-515,-523.8])
        p=append(p,vector(-269.95,373.3,height));
    var path=[];
    for(var point in p) path=append(path,point*millimeter);
    return path;
}
function yJacket(context is Context,id is Id,pts is array,u is Vector,label is string,isSleeve is boolean)
{
    if(isSleeve)
        opFitSpline(context,id+"path",{"points":pts,"startDerivative":u*584*millimeter,"endDerivative":vector(0,0,-584)*millimeter});
    else
        opFitSpline(context,id+"path",{"points":pts});
    const spine=qCreatedBy(id+"path",EntityType.EDGE);
    const startLine=evEdgeTangentLine(context,{"edge":spine,"parameter":0});
    var profile=newSketchOnPlane(context,id+"section",{"sketchPlane":plane(startLine.origin,startLine.direction)});
    skCircle(profile,"sleeve",{"center":vector(0,0)*millimeter,"radius":(isSleeve?4.25:0.5)*millimeter});
    if(isSleeve) skCircle(profile,"clearance",{"center":vector(0,0)*millimeter,"radius":3.96*millimeter});
    skSolve(profile);
    opSweep(context,id+"jacket",{"profiles":qSketchRegion(id+"section",true),"path":spine});
    const jacket=qCreatedBy(id+"jacket",EntityType.BODY);
    setProperty(context,{"entities":jacket,"propertyType":PropertyType.NAME,"value":"Bed wire - "~label});
    setProperty(context,{"entities":jacket,"propertyType":PropertyType.APPEARANCE,"value":isSleeve?color(0.04,0.64,0.57):color(0.59,0.34,0.83)});
    opDeleteBodies(context,id+"curves",{"entities":qUnion([qCreatedBy(id+"section",EntityType.BODY),qCreatedBy(id+"path",EntityType.BODY)])});
}

annotation { "Feature Type Name" : "Y120 cable return" }
export const y120Return=defineFeature(function(context is Context,id is Id,definition is map)
    precondition {
        annotation { "Name" : "Show moving sleeve", "Default" : true }
        definition.sleeve is boolean;
        annotation { "Name" : "Show probe pair", "Default" : true }
        definition.probes is boolean;
        annotation { "Name" : "Replace imported leads with 29A conductors", "Default" : true }
        definition.nativeWires is boolean;
    }
    {
        const place=getVariable(context,"bedWirePose");
        const h=getVariable(context,"yFrameZ")[2]/millimeter;
        const start=(place*(vector(-253,282,-312)*millimeter))/millimeter;
        const x=place.linear*vector(1,0,0);
        const u=place.linear*vector(0,1,0);
        const pts=yReturn(start,u,h);
        setVariable(context,"bedWirePath",pts);
        setVariable(context,"bedWireX",x);
        setVariable(context,"bedWireY",u);
        if(definition.sleeve) yJacket(context,id+"outer",pts,u,"Y120 sleeve 8.5 mm",true);
        if(definition.probes)
        {
            const routes=[[[-152.13,284,-318.3],[-152.13,281.432,-318.3],[-152.13,278.864,-318.3],[-152.13,276.296,-318.3],[-152.13,273.728,-318.3],[-152.13,271.16,-318.3],[-152.13,268.6057,-318.14258],[-152.13,266.09006,-317.67269],[-152.13,263.65115,-316.89746],[-152.13,261.3259,-315.82861],[-152.13,259.14949,-314.48232],[-152.13,257.15487,-312.87897],[-152.13,255.37223,-311.04283],[-152.13,253.82855,-309.00168],[-152.13,252.57145,-307.10766],[-152.13,251.31436,-305.21363],[-152.13,250.05726,-303.31961],[-152.13,248.80017,-301.42558],[-152.13,247.54307,-299.53156],[-152.13,246.28598,-297.63754],[-152.13,245.59228,-296.82483],[-152.13,244.72452,-296.20137],[-152.13,243.73296,-295.80324],[-152.13,242.675,-295.6535],[-152.13,242.325,-295.6465],[-152.30702,241.43526,-295.62871],[-152.81111,240.68098,-295.61362],[-153.56555,240.17698,-295.60354],[-154.45546,240.0,-295.6],[-157.1252,240.0,-295.6],[-159.79493,240.0,-295.6],[-162.46467,240.0,-295.6],[-165.1344,240.0,-295.6],[-167.80413,240.0,-295.6],[-170.47387,240.0,-295.6],[-173.1436,240.0,-295.6],[-175.81334,240.0,-295.6],[-178.48307,240.0,-295.6],[-181.1528,240.0,-295.6],[-183.82254,240.0,-295.6],[-186.49227,240.0,-295.6],[-189.162,240.0,-295.6],[-191.83174,240.0,-295.6],[-194.50147,240.0,-295.6],[-197.17121,240.0,-295.6],[-199.84094,240.0,-295.6],[-202.51067,240.0,-295.6],[-205.18041,240.0,-295.6],[-207.85014,240.0,-295.6],[-210.51988,240.0,-295.6],[-213.18961,240.0,-295.6],[-215.85934,240.0,-295.6],[-218.52908,240.0,-295.6],[-221.19881,240.0,-295.6],[-223.86854,240.0,-295.6],[-226.53828,240.0,-295.6],[-229.14415,240.12078,-295.79324],[-231.6709,240.47944,-296.36711],[-234.04185,241.06511,-297.30418],[-236.185,241.86,-298.576],[-237.74358,242.5527,-299.68433],[-239.33229,243.366,-300.7708],[-240.88197,244.37507,-301.74349],[-242.37389,245.56771,-302.59064],[-243.79,246.9295,-303.302],[-244.866,248.0593,-303.80413],[-245.93147,249.18934,-304.24748],[-247.00356,250.34887,-304.58641],[-248.07741,251.53265,-304.8194],[-249.14816,252.73531,-304.94539],[-250.46242,254.22525,-305.03434],[-251.49847,255.61436,-305.22095],[-252.27143,257.1253,-305.61779],[-252.74865,258.69426,-306.20811],[-252.91,260.255,-306.967],[-252.91,261.62698,-307.71179],[-252.91,262.99897,-308.45658],[-252.92456,263.50235,-308.69113],[-252.96799,264.02926,-308.8617],[-253.03951,264.57035,-308.96527],[-253.13785,265.116,-309.0],[-253.25117,265.67104,-309.0],[-253.31616,266.036,-309.0],[-253.3627,266.40377,-309.0],[-253.39067,266.77341,-309.0],[-253.4,267.144,-309.0],[-253.4,268.0,-309.0]],[[-154.67,284,-318.3],[-154.67,281.432,-318.3],[-154.67,278.864,-318.3],[-154.67,276.296,-318.3],[-154.67,273.728,-318.3],[-154.67,271.16,-318.3],[-154.67,268.6057,-318.14258],[-154.67,266.09006,-317.67269],[-154.67,263.65115,-316.89746],[-154.67,261.3259,-315.82861],[-154.67,259.14949,-314.48232],[-154.67,257.15487,-312.87897],[-154.67,255.37223,-311.04283],[-154.67,253.82855,-309.00168],[-154.67,252.48577,-306.97855],[-154.67,251.14299,-304.95543],[-154.67,249.8002,-302.93231],[-154.67,248.45742,-300.90918],[-154.67,247.11464,-298.88606],[-154.67,245.77186,-296.86294],[-154.67,245.35529,-296.37325],[-154.67,244.83506,-295.99552],[-154.67,244.24046,-295.75101],[-154.67,243.605,-295.6535],[-154.67,243.395,-295.6465],[-154.77625,242.86116,-295.62871],[-155.07881,242.40859,-295.61362],[-155.53163,242.10619,-295.60354],[-156.06577,242.0,-295.6],[-158.67587,242.0,-295.6],[-161.28596,242.0,-295.6],[-163.89605,242.0,-295.6],[-166.50615,242.0,-295.6],[-169.11624,242.0,-295.6],[-171.72633,242.0,-295.6],[-174.33642,242.0,-295.6],[-176.94652,242.0,-295.6],[-179.55661,242.0,-295.6],[-182.1667,242.0,-295.6],[-184.77679,242.0,-295.6],[-187.38689,242.0,-295.6],[-189.99698,242.0,-295.6],[-192.60707,242.0,-295.6],[-195.21717,242.0,-295.6],[-197.82726,242.0,-295.6],[-200.43735,242.0,-295.6],[-203.04744,242.0,-295.6],[-205.65754,242.0,-295.6],[-208.26763,242.0,-295.6],[-210.87772,242.0,-295.6],[-213.48781,242.0,-295.6],[-216.09791,242.0,-295.6],[-218.708,242.0,-295.6],[-221.31809,242.0,-295.6],[-223.92819,242.0,-295.6],[-226.53828,242.0,-295.6],[-229.14415,242.12078,-295.79324],[-231.6709,242.47944,-296.36711],[-234.04185,243.06511,-297.30418],[-236.185,243.86,-298.576],[-237.48999,244.43999,-299.50399],[-239.18385,245.30891,-300.7263],[-240.78722,246.36876,-301.91968],[-242.28585,247.61011,-303.07352],[-243.66643,249.02195,-304.17758],[-244.61022,250.09158,-304.94834],[-245.55401,251.16121,-305.7191],[-246.2774,251.99467,-306.23309],[-247.02245,252.87969,-306.61228],[-247.77843,253.80356,-306.85123],[-248.5345,254.753,-306.9465],[-248.7655,255.047,-306.9535],[-249.41681,256.0201,-307.04944],[-249.90101,257.06324,-307.28975],[-250.19927,258.13586,-307.66509],[-250.3,259.19624,-308.16087],[-250.3,261.10479,-309.16968],[-250.3,263.01335,-310.17849],[-250.3,263.51124,-310.4041],[-250.3,264.03282,-310.56768],[-250.3,264.57038,-310.6668],[-250.3,265.116,-310.7],[-250.3,266.558,-310.7],[-250.3,268.0,-310.7]]];
            for(var j,points in routes)
            {
                var p=[];
                for(var z in points) p=append(p,place*(vector(z[0],z[1],z[2])*millimeter));
                yJacket(context,id+("probe"~j),p,u,"MZ"~(j+1)~" probe lead",false);
            }
        }
        if(definition.nativeWires)
        {
            const remove=getVariable(context,"yImportedLeads");
            if(size(evaluateQuery(context,remove))!=4) throw regenError("Check the four embedded heater leads.");
            opDeleteBodies(context,id+"retireLeads",{"entities":remove});
        }
    },{"sleeve":true,"probes":true,"nativeWires":true});
