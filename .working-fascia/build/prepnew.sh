set -e
sed "s/openplate/b06p/g;s/openblack/b06black/g" oplates.py > rearicons.py
python rearicons.py
sed "s/openplate/b06p/g;s/openpack/rearpack/g;" oproject.py > rearpackage.py
python rearpackage.py
sed "s/openpack/rearpack/g;s/176947/251145/g;s/assert np.allclose(sc.extents.*/print('size',s.extents)/;s/^assert np.allclose(s.extents.*/assert np.allclose(s.extents,[279.81,264.06,93.01],atol=.1)/" finalplate.py > rearverify.py
python rearverify.py
cd rearcheck
flatpak run com.bambulab.BambuStudio --outputdir "$PWD" --arrange 0 --orient 0 --slice 1 "$(realpath '../rearpack/H2S - curved front.3mf')" > check.log 2>&1
head -10 plate_1.gcode
cat check.log | tail -4
grep -E 'warning_message|return_code' result.json
