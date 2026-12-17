FeatureScript 3149;
import(path : "onshape/std/common.fs", version : "3149.0");

Modules::import(path : "99da2b5a067939f0af1033e2", version : "3a7a3f1f347550866bc3f4b3");

// Radial carrier replacement, after T-frame, cable guides and wiring.
// All nominal centers are in the level, zero-lift workspace frame in mm.
const v2Stock = [
    [0, false, vector(-333.7955,65.2047,-349.5), vector(132.209,90.4095,43.0)],
    [0, false, vector(-301.5662,72.5953,-344.0694), vector(58.8558,42.9093,3.0)],
    [0, false, vector(-308.8492,82.8772,-344.0694), vector(58.8558,42.9093,3.0)],
    [0, false, vector(-311.1239,73.5456,-347.75), vector(71.0621,54.4016,3.0)],
    [0, false, vector(-275.1372,99.0361,-349.425), vector(18.9217,25.3479,12.75)],
    [0, false, vector(-270.0534,90.0383,-348.6), vector(10.3486,9.0705,5.6)],
    [0, false, vector(-271.9241,88.4448,-348.6), vector(5.8074,5.9026,4.4)],
    [0, false, vector(-282.1917,107.1748,-348.6), vector(10.3486,9.0705,5.6)],
    [0, false, vector(-284.0625,105.5813,-348.6), vector(5.8074,5.9026,4.4)],
    [0, true, vector(-315.0,70.8,-340.5), vector(12.0,12.0,11.0)],
    [0, true, vector(-315.0,70.8,-325.6), vector(10.0,10.0,32.2)],
    [1, false, vector(-56.2045,65.2047,-349.5), vector(132.209,90.4095,43.0)],
    [1, false, vector(-81.1508,82.8772,-344.0694), vector(58.8558,42.9093,3.0)],
    [1, false, vector(-88.4338,72.5953,-344.0694), vector(58.8558,42.9093,3.0)],
    [1, false, vector(-78.8761,73.5456,-347.75), vector(71.0621,54.4016,3.0)],
    [1, false, vector(-114.8628,99.0361,-349.425), vector(18.9217,25.3479,12.75)],
    [1, false, vector(-107.8083,107.1748,-348.6), vector(10.3486,9.0705,5.6)],
    [1, false, vector(-105.9375,105.5813,-348.6), vector(5.8074,5.9026,4.4)],
    [1, false, vector(-119.9466,90.0383,-348.6), vector(10.3486,9.0705,5.6)],
    [1, false, vector(-118.0759,88.4448,-348.6), vector(5.8074,5.9026,4.4)],
    [1, true, vector(-75.0,70.8,-340.5), vector(12.0,12.0,11.0)],
    [1, true, vector(-75.0,70.8,-325.6), vector(10.0,10.0,32.2)],
    [2, false, vector(-202.3256,314.15,-348.7), vector(55.5488,171.4,44.6)],
    [2, false, vector(-201.3,263.8,-344.0694), vector(3.0,70.0,3.0)],
    [2, false, vector(-188.7,263.8,-344.0694), vector(3.0,70.0,3.0)],
    [2, false, vector(-195.0,271.05,-347.75), vector(10.0,80.0,3.0)],
    [2, false, vector(-195.0,228.05,-349.425), vector(30.0,5.2,12.75)],
    [2, false, vector(-205.5,228.625,-348.6), vector(5.6,9.65,5.6)],
    [2, false, vector(-205.5,230.45,-348.6), vector(4.4,4.0,4.4)],
    [2, false, vector(-184.5,228.625,-348.6), vector(5.6,9.65,5.6)],
    [2, false, vector(-184.5,230.45,-348.6), vector(4.4,4.0,4.4)],
    [2, true, vector(-195.0,275.8,-340.5), vector(12.0,12.0,11.0)],
    [2, true, vector(-195.0,275.8,-325.6), vector(10.0,10.0,32.2)]
];
const v2Modules = [
    [0, 0, vector(-328.0947,69.5787,-349.5), vector(143.6107,99.1574,43.0), "V2 FL - One-piece arm 01", vector(0.2118,0.2706,0.3294)],
    [0, 0, vector(-308.0638,75.7131,-361.0), vector(88.5387,67.594,8.0), "V2 FL - MGNR12R100HM 02", vector(0.549,0.6157,0.6667)],
    [0, 0, vector(-338.6647,54.0375,-364.0), vector(5.5,5.5,11.0), "V2 FL - Rail M3 x 8 03", vector(0.3255,0.3882,0.451)],
    [0, 0, vector(-338.6647,54.0375,-367.0), vector(4.38,4.38,4.0), "V2 FL - M3 heat insert envelope 04", vector(0.7882,0.5686,0.2627)],
    [0, 0, vector(-318.2641,68.4879,-364.0), vector(5.5,5.5,11.0), "V2 FL - Rail M3 x 8 05", vector(0.3255,0.3882,0.451)],
    [0, 0, vector(-318.2641,68.4879,-367.0), vector(4.38,4.38,4.0), "V2 FL - M3 heat insert envelope 06", vector(0.7882,0.5686,0.2627)],
    [0, 0, vector(-297.8635,82.9384,-364.0), vector(5.5,5.5,11.0), "V2 FL - Rail M3 x 8 07", vector(0.3255,0.3882,0.451)],
    [0, 0, vector(-297.8635,82.9384,-367.0), vector(4.38,4.38,4.0), "V2 FL - M3 heat insert envelope 08", vector(0.7882,0.5686,0.2627)],
    [0, 0, vector(-277.4629,97.3888,-364.0), vector(5.5,5.5,11.0), "V2 FL - Rail M3 x 8 09", vector(0.3255,0.3882,0.451)],
    [0, 0, vector(-277.4629,97.3888,-367.0), vector(4.38,4.38,4.0), "V2 FL - M3 heat insert envelope 10", vector(0.7882,0.5686,0.2627)],
    [0, 1, vector(-314.9997,70.8002,-357.0), vector(42.8753,41.1854,10.0), "V2 FL - MGN12C short 11", vector(0.3765,0.4627,0.502)],
    [0, 1, vector(-315.0,70.8,-346.0), vector(42.1782,43.7491,12.0), "V2 FL - Shoe with lower seat 12", vector(0.0,0.5765,0.5686)],
    [0, 1, vector(-315.0,70.8,-336.7), vector(33.6242,34.3858,6.6), "V2 FL - Top clamp 13", vector(0.2235,0.7412,0.698)],
    [0, 1, vector(-315.34,58.3046,-343.5), vector(5.5,5.5,23.0), "V2 FL - Clamp M3 x 20 14", vector(0.6549,0.7098,0.749)],
    [0, 1, vector(-326.9004,74.6251,-343.5), vector(5.5,5.5,23.0), "V2 FL - Clamp M3 x 20 15", vector(0.6549,0.7098,0.749)],
    [0, 1, vector(-303.0996,66.9749,-343.5), vector(5.5,5.5,23.0), "V2 FL - Clamp M3 x 20 16", vector(0.6549,0.7098,0.749)],
    [0, 1, vector(-314.66,83.2954,-343.5), vector(5.5,5.5,23.0), "V2 FL - Clamp M3 x 20 17", vector(0.6549,0.7098,0.749)],
    [0, 2, vector(-315.0,70.8,-340.5), vector(16.0,16.0,15.0), "V2 FL - M5 ball D16 18", vector(0.7882,0.5686,0.2627)],
    [0, 2, vector(-315.0,70.8,-324.5), vector(4.94,4.94,30.0), "V2 FL - M5 x 30 flat point 19", vector(0.6549,0.7098,0.749)],
    [0, 2, vector(-315.0,70.8,-329.0), vector(7.0,7.0,8.0), "V2 FL - Spacer 7 x 5.4 x 8 20", vector(0.6549,0.7098,0.749)],
    [0, 2, vector(-315.0,70.8,-320.0), vector(8.3932,9.1979,10.0), "V2 FL - M5 hex 10 21", vector(0.5961,0.6471,0.6784)],
    [1, 0, vector(-61.9053,69.5787,-349.5), vector(143.6107,99.1574,43.0), "V2 FR - One-piece arm 22", vector(0.2118,0.2706,0.3294)],
    [1, 0, vector(-81.9362,75.7131,-361.0), vector(88.5387,67.594,8.0), "V2 FR - MGNR12R100HM 23", vector(0.549,0.6157,0.6667)],
    [1, 0, vector(-51.3353,54.0375,-364.0), vector(5.5,5.5,11.0), "V2 FR - Rail M3 x 8 24", vector(0.3255,0.3882,0.451)],
    [1, 0, vector(-51.3353,54.0375,-367.0), vector(4.38,4.38,4.0), "V2 FR - M3 heat insert envelope 25", vector(0.7882,0.5686,0.2627)],
    [1, 0, vector(-71.7359,68.4879,-364.0), vector(5.5,5.5,11.0), "V2 FR - Rail M3 x 8 26", vector(0.3255,0.3882,0.451)],
    [1, 0, vector(-71.7359,68.4879,-367.0), vector(4.38,4.38,4.0), "V2 FR - M3 heat insert envelope 27", vector(0.7882,0.5686,0.2627)],
    [1, 0, vector(-92.1365,82.9384,-364.0), vector(5.5,5.5,11.0), "V2 FR - Rail M3 x 8 28", vector(0.3255,0.3882,0.451)],
    [1, 0, vector(-92.1365,82.9384,-367.0), vector(4.38,4.38,4.0), "V2 FR - M3 heat insert envelope 29", vector(0.7882,0.5686,0.2627)],
    [1, 0, vector(-112.5371,97.3888,-364.0), vector(5.5,5.5,11.0), "V2 FR - Rail M3 x 8 30", vector(0.3255,0.3882,0.451)],
    [1, 0, vector(-112.5371,97.3888,-367.0), vector(4.38,4.38,4.0), "V2 FR - M3 heat insert envelope 31", vector(0.7882,0.5686,0.2627)],
    [1, 1, vector(-75.0003,70.8002,-357.0), vector(42.8753,41.1854,10.0), "V2 FR - MGN12C short 32", vector(0.3765,0.4627,0.502)],
    [1, 1, vector(-75.0,70.8,-346.0), vector(42.1782,43.7491,12.0), "V2 FR - Shoe with lower seat 33", vector(0.0,0.5765,0.5686)],
    [1, 1, vector(-75.0,70.8,-336.7), vector(33.6242,34.3858,6.6), "V2 FR - Top clamp 34", vector(0.2235,0.7412,0.698)],
    [1, 1, vector(-63.0996,74.6251,-343.5), vector(5.5,5.5,23.0), "V2 FR - Clamp M3 x 20 35", vector(0.6549,0.7098,0.749)],
    [1, 1, vector(-74.66,58.3046,-343.5), vector(5.5,5.5,23.0), "V2 FR - Clamp M3 x 20 36", vector(0.6549,0.7098,0.749)],
    [1, 1, vector(-75.34,83.2954,-343.5), vector(5.5,5.5,23.0), "V2 FR - Clamp M3 x 20 37", vector(0.6549,0.7098,0.749)],
    [1, 1, vector(-86.9004,66.9749,-343.5), vector(5.5,5.5,23.0), "V2 FR - Clamp M3 x 20 38", vector(0.6549,0.7098,0.749)],
    [1, 2, vector(-75.0,70.8,-340.5), vector(16.0,16.0,15.0), "V2 FR - M5 ball D16 39", vector(0.7882,0.5686,0.2627)],
    [1, 2, vector(-75.0,70.8,-324.5), vector(4.94,4.94,30.0), "V2 FR - M5 x 30 flat point 40", vector(0.6549,0.7098,0.749)],
    [1, 2, vector(-75.0,70.8,-329.0), vector(7.0,7.0,8.0), "V2 FR - Spacer 7 x 5.4 x 8 41", vector(0.6549,0.7098,0.749)],
    [1, 2, vector(-75.0,70.8,-320.0), vector(8.3932,9.1979,10.0), "V2 FR - M5 hex 10 42", vector(0.5961,0.6471,0.6784)],
    [2, 0, vector(-202.3256,307.325,-348.7), vector(55.5488,185.05,44.6), "V2 Rear - One-piece arm 43", vector(0.2118,0.2706,0.3294)],
    [2, 0, vector(-195.0,267.3,-361.0), vector(12.0,100.0,8.0), "V2 Rear - MGNR12R100HM 44", vector(0.549,0.6157,0.6667)],
    [2, 0, vector(-195.0,304.8,-364.0), vector(5.5,5.5,11.0), "V2 Rear - Rail M3 x 8 45", vector(0.3255,0.3882,0.451)],
    [2, 0, vector(-195.0,304.8,-367.0), vector(4.38,4.38,4.0), "V2 Rear - M3 heat insert envelope 46", vector(0.7882,0.5686,0.2627)],
    [2, 0, vector(-195.0,279.8,-364.0), vector(5.5,5.5,11.0), "V2 Rear - Rail M3 x 8 47", vector(0.3255,0.3882,0.451)],
    [2, 0, vector(-195.0,279.8,-367.0), vector(4.38,4.38,4.0), "V2 Rear - M3 heat insert envelope 48", vector(0.7882,0.5686,0.2627)],
    [2, 0, vector(-195.0,254.8,-364.0), vector(5.5,5.5,11.0), "V2 Rear - Rail M3 x 8 49", vector(0.3255,0.3882,0.451)],
    [2, 0, vector(-195.0,254.8,-367.0), vector(4.38,4.38,4.0), "V2 Rear - M3 heat insert envelope 50", vector(0.7882,0.5686,0.2627)],
    [2, 0, vector(-195.0,229.8,-364.0), vector(5.5,5.5,11.0), "V2 Rear - Rail M3 x 8 51", vector(0.3255,0.3882,0.451)],
    [2, 0, vector(-195.0,229.8,-367.0), vector(4.38,4.38,4.0), "V2 Rear - M3 heat insert envelope 52", vector(0.7882,0.5686,0.2627)],
    [2, 1, vector(-195.0,275.7996,-357.0), vector(27.0,35.6884,10.0), "V2 Rear - MGN12C short 53", vector(0.3765,0.4627,0.502)],
    [2, 1, vector(-195.0,275.8,-346.0), vector(34.6,28.0,12.0), "V2 Rear - Shoe with lower seat 54", vector(0.0,0.5765,0.5686)],
    [2, 1, vector(-195.0,275.8,-336.7), vector(28.0,24.8,6.6), "V2 Rear - Top clamp 55", vector(0.2235,0.7412,0.698)],
    [2, 1, vector(-205.0,283.3,-343.5), vector(5.5,5.5,23.0), "V2 Rear - Clamp M3 x 20 56", vector(0.6549,0.7098,0.749)],
    [2, 1, vector(-185.0,283.3,-343.5), vector(5.5,5.5,23.0), "V2 Rear - Clamp M3 x 20 57", vector(0.6549,0.7098,0.749)],
    [2, 1, vector(-205.0,268.3,-343.5), vector(5.5,5.5,23.0), "V2 Rear - Clamp M3 x 20 58", vector(0.6549,0.7098,0.749)],
    [2, 1, vector(-185.0,268.3,-343.5), vector(5.5,5.5,23.0), "V2 Rear - Clamp M3 x 20 59", vector(0.6549,0.7098,0.749)],
    [2, 2, vector(-195.0,275.8,-340.5), vector(16.0,16.0,15.0), "V2 Rear - M5 ball D16 60", vector(0.7882,0.5686,0.2627)],
    [2, 2, vector(-195.0,275.8,-324.5), vector(4.94,4.94,30.0), "V2 Rear - M5 x 30 flat point 61", vector(0.6549,0.7098,0.749)],
    [2, 2, vector(-195.0,275.8,-329.0), vector(7.0,7.0,8.0), "V2 Rear - Spacer 7 x 5.4 x 8 62", vector(0.6549,0.7098,0.749)],
    [2, 2, vector(-195.0,275.8,-320.0), vector(8.0,9.2376,10.0), "V2 Rear - M5 hex 10 63", vector(0.5961,0.6471,0.6784)]
];

annotation { "Feature Type Name" : "Hybrid V2 radial lift" }
export const fitHybridV2 = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
        annotation { "Name" : "Highlight socket and clamp", "Default" : true }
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
                throw regenError("The V2 slide is outside the physical stops.");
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
            for (var j = 0; j < size(v2Stock); j += 1)
            {
                const ref = v2Stock[j];
                if (ref[1]) continue;
                if (norm(pt - ref[2] - lift[ref[0]]) < 0.18 && norm(ext - ref[3]) < 0.25)
                {
                    at = j;
                    break;
                }
            }
            if (at < 0)
            {
                const localPt = (inverse(place) * (pt * millimeter)) / millimeter;
                for (var j = 0; j < size(v2Stock); j += 1)
                {
                    const ref = v2Stock[j];
                    if (!ref[1] || norm(localPt - ref[2]) > 6) continue;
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
            if (matchedOld[at] == true) throw regenError("Duplicate magnetic lift component " ~ at);
            matchedOld[at] = true;
            remove = append(remove,item);
        }
        if (size(remove) != 33)
        {
            var missing = "";
            for (var i=0;i<33;i+=1) if (matchedOld[i] != true) missing ~= " " ~ i;
            throw regenError("Check original lift. Missing references" ~ missing);
        }
        opDeleteBodies(context,id+"parkMagnetic",{"entities":qUnion(remove)});
        var inst = newInstantiator(id+"newSupports");
        const source = addInstance(inst, Modules::build, {});
        instantiate(context,inst);
        const parts = evaluateQuery(context,qBodyType(source,BodyType.SOLID));
        if (size(parts)!=63) throw regenError("Expected 63 V2 bodies. Received " ~ size(parts));
        var groups = [[],[],[],[],[],[],[]];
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
            for (var j=0;j<size(v2Modules);j+=1)
            {
                if (norm(pt-v2Modules[j][2]) < 0.20 && norm(ext-v2Modules[j][3]) < 0.28)
                {
                    at = j;
                    break;
                }
            }
            if (at<0) throw regenError("No match at " ~ pt ~ " size " ~ ext);
            if (used[at]==true) throw regenError("Duplicate V2 body " ~ at);
            used[at]=true;
            const ref = v2Modules[at];
            const key = (ref[1]==2 ? 6 : ref[0] + 3 * ref[1]);
            groups[key] = append(groups[key],part);
            setProperty(context,{"entities":part,"propertyType":PropertyType.NAME,"value":ref[4]});
            var rgb=ref[5];
            if (at % 21 == 0) rgb=vector(main[0],main[1],main[2])/255;
            if (!definition.highlight && (at % 21 == 11 || at % 21 == 12)) rgb=vector(accent[0],accent[1],accent[2])/255;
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
        setVariable(context,"hybridSlideMM",slide);
    });
