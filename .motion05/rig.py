from pathlib import Path
from html import escape
src=Path('../.work-hubclamp/install120/wired.fs').read_text()
script=src[:src.index('annotation { "Feature Type Name"')] + '''
function mc05(context is Context, id is Id, owner is Query, p is Vector, x is Vector, z is Vector)
{
    opMateConnector(context,id,{"coordSystem":coordSystem(p*millimeter,x,z),"owner":owner});
}

annotation { "Feature Type Name" : "Y120 motion groups" }
export const motion05 = defineFeature(function(context is Context, id is Id, definition is map)
    precondition
    {
    }
    {
        const z = vector(0,0,1);
        const ex = vector(1,0,0);
        const ey = vector(0,1,0);
        const o = vector(-195,140.0820323027551,-358);
        const pins = [vector(-315,70.8,-358), vector(-75,70.8,-358), vector(-195,255.8,-358)];
''' +src[src.index('        var groups='):src.index('        if (definition.tilt>0')] + '''
        const labels=["Bed - Y120","FL - fork","FR - fork","RE - fork","FL - slide","FR - slide","RE - slide","FL - PHS6","FR - PHS6","RE - PHS6","Ground - axes","Y - bridge datum","X - nozzle datum","Sweep - 20 deg"];
        var owners=[];
        for (var i=0;i<14;i+=1)
        {
            const key=id+("unit"~i);
            if(i<10)
                opCreateCompositePart(context,key,{"bodies":qUnion(groups[i]),"closed":true});
            else
            {
                const locations=[vector(-195,140,-547),vector(-195,211,-160),vector(-195.004,153.251,-204.809),vector(-195,140,-540)];
                const c=locations[i-10];
                const radius=[9,3,0.2,7][i-10];
                fCylinder(context,key,{"bottomCenter":c*millimeter,"topCenter":(c+z*3)*millimeter,"radius":radius*millimeter});
            }
            const owner=qCreatedBy(key,EntityType.BODY);
            setProperty(context,{"entities":owner,"propertyType":PropertyType.NAME,"value":labels[i]});
            owners=append(owners,owner);
        }
        for (var i=0;i<3;i+=1)
        {
            const p=pins[i];
            const dir=normalize(o-p);
            const tr=cross(z,dir);
            const base=id+("port"~i);
            mc05(context,base+"a",owners[1+i],p,ex,z);
            mc05(context,base+"b",owners[10],p,ex,z);
            mc05(context,base+"c",owners[4+i],p,z,dir);
            mc05(context,base+"d",owners[0],p,z,dir);
            mc05(context,base+"e",owners[7+i],p,z,dir);
            mc05(context,base+"f",owners[4+i],p,z,dir);
            mc05(context,base+"g",owners[7+i],p,z,tr);
            mc05(context,base+"h",owners[1+i],p,z,tr);
        }
        const pivot=vector(-195,140,-540);
        mc05(context,id+"ya",owners[11],o,z,ey);
        mc05(context,id+"yb",owners[10],o,z,ey);
        mc05(context,id+"xa",owners[12],o,z,ex);
        mc05(context,id+"xb",owners[11],o,z,ex);
        mc05(context,id+"ta",owners[13],pivot,ex,z);
        mc05(context,id+"tb",owners[10],pivot,ex,z);
        mc05(context,id+"pa",owners[0],o,ex,z);
        mc05(context,id+"pb",owners[13],pivot,ey,vector(sin(20*degree),0,cos(20*degree)));
    });
'''
Path('out/05B Y120 joints.fs').write_text(script)
Path('web/index.html').write_text('<h1>05 • Printer motion</h1><pre>'+escape(script)+'</pre>')
