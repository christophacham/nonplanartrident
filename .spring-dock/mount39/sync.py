from pathlib import Path
p=Path('mount39/web/installation.txt')
s=p.read_text().replace('for (var p in points39)\n            {\n                if (norm(ctr','''if (bb.maxCorner[2] - bb.minCorner[2] > 100 * millimeter)
            {
                groups[6] = append(groups[6],part);
                continue;
            }
            for (var p in points39)
            {
                if (norm(ctr''').replace('const role = p[0] == 0 && p[1] == 40 ? 6 : p[0];','const role = p[0];').replace('for (var j = 0; j < 7; j += 1)','for (var j = 1; j < 7; j += 1)').replace('Check group " ~ j ~ "."','Check group " ~ j ~ ", count " ~ size(groups[j]) ~ "."')
assert len(s)==6830
Path('mount39/39A Passive cutter cycle.fs').write_text(s)
