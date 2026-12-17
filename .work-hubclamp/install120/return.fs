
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
            const routes=PROBE_XYZ;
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
