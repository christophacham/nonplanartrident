from pathlib import Path
q=Path('../outputs/R2 250/Twin guide screw dock/Source/36A Cutter travel.fs').read_text()
q=q.replace('// Pose the parked 27-body insert. Values are in the common printer coordinate system.','// Pose either the C pivot dock or its V14 predecessor at the original printer datum.')
q=q.replace('        var drive = [];','''        const allItems = evaluateQuery(context, qBodyType(qEverything(EntityType.BODY), BodyType.SOLID));
        if (size(allItems) == 20)
        {
            var rockerSet = [];
            var crankSet = [];
            for (var solid in allItems)
            {
                const extent = evBox3d(context, { "topology" : solid, "tight" : true });
                const mid = (extent.minCorner + extent.maxCorner) / 2;
                if (nearDock(mid,-364.076,25.7,-100.084) || nearDock(mid,-355.310,27.95,-101.795))
                    rockerSet = append(rockerSet, solid);
                if (nearDock(mid,-365.239,18.55,-89.654) || nearDock(mid,-367.027,22.05,-80.500))
                    crankSet = append(crankSet, solid);
            }
            if (size(rockerSet) != 2 || size(crankSet) != 2)
                throw regenError("Use the parked C import at its original location.");
            const distanceDown = definition.drop / millimeter;
            if (distanceDown > 0.00001)
            {
                const heightLeft = 13 - distanceDown;
                const radiusTip = sqrt(22.15*22.15 + 1.4*1.4);
                const rockerAngle = asin((heightLeft - 1.4)/radiusTip) + asin(1.4/radiusTip);
                const slotAngle = rockerAngle + 52.070593769 * degree;
                const crankAngle = slotAngle + asin((4.55*sin(slotAngle)-23*cos(slotAngle))/17.5);
                const axisC = line(vector(-369,0,-120.809)*millimeter, vector(0,-1,0));
                const axisS = line(vector(-364.45,0,-97.809)*millimeter, vector(0,-1,0));
                opTransform(context,id+"pivotC",{"bodies":qUnion(rockerSet),"transform":rotationAround(axisC,rockerAngle - 35.127379748443*degree)});
                opTransform(context,id+"servoC",{"bodies":qUnion(crankSet),"transform":rotationAround(axisS,crankAngle - 98.468411323749*degree)});
            }
            return;
        }
        var drive = [];''')
Path('fs/c.txt').write_text(q)
Path('../outputs/R2 250/Crossbow C/Source/36A Cutter travel.fs').write_text(q)
