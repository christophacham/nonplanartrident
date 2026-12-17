from pathlib import Path
p=Path('fgen.py');s=p.read_text().replace('Passive cutter cycle','M3 screw option').replace("39A M3 screw option.fs","39D M3 screw option.fs").replace('passiveCycle','screwCycle').replace('const counts = [11,13,1,3,1,2];','const counts = [11,12,1,3,1,2];').replace('Use the original 39 bench.','Use the 39C screw bench.')
s=s.replace('        annotation { "Name" : "Cycle %', '''        annotation { "Name" : "Show slide and screw only", "Default" : false }
        definition.detail is boolean;
        annotation { "Name" : "Explode screw and insert", "Default" : false }
        definition.explode is boolean;
        annotation { "Name" : "Cycle %''')
s=s.replace('        const items =', '''        var slideOnly = [];
        var screwOnly = [];
        var insertOnly = [];
        const items =''')
s=s.replace('                    groups[p[0]]', '''                    if (p[0] == 1 && p[1] == 9.9)
                        slideOnly = append(slideOnly,obj);
                    if (p[0] == 1 && p[1] == -3.56 && p[3] == -17.575)
                        screwOnly = append(screwOnly,obj);
                    if (p[0] == 1 && p[1] == -3.56 && p[3] == -10.4)
                        insertOnly = append(insertOnly,obj);
                    groups[p[0]]''')
s=s.replace('        // Bench faces', '''        if (definition.detail || definition.explode)
        {
            if (size(slideOnly) != 1 || size(screwOnly) != 1 || size(insertOnly) != 1)
                throw regenError("Expected the axial M3 slide, screw and insert.");
            const keep = qUnion([qUnion(slideOnly),qUnion(screwOnly),qUnion(insertOnly)]);
            opDeleteBodies(context,id+"removeTestRig",{"entities":qSubtraction(qBodyType(qEverything(EntityType.BODY),BodyType.SOLID),keep)});
            if (definition.explode)
            {
                opTransform(context,id+"liftInsert",{"bodies":qUnion(insertOnly),"transform":transform(vector(0,0,9)*millimeter)});
                opTransform(context,id+"liftScrew",{"bodies":qUnion(screwOnly),"transform":transform(vector(0,0,34)*millimeter)});
            }
            return;
        }
        // Bench faces''')
p.write_text(s)
p=Path('genkit.py');s=p.read_text().replace('the spring dock and its fit parts','the axial M3 option').replace("('Graphite','02 Guide and spacers'),('Red','03 Slider'),('Fine','Complete spring dock')","('Red','02 M3 slide')");p.write_text(s)
p=Path('film23.py');s=p.read_text().replace('V24     /     PASSIVE CROSSBOW','39C     /     M3 OPTION').replace('b/contact pin','b/contact screw').replace('Pin drop','Drop').replace("'Pin'","'M3'").replace('the pin','the screw').replace('The pin','The screw').replace('raised pin','raised screw').replace('Move right. The spring pulls the slide','Move right. The spring pulls the slide');p.write_text(s)
p=Path('slicing.py');s=p.read_text().replace('if i==0:m.apply_transform','if i in (0,1):m.apply_transform');p.write_text(s)
