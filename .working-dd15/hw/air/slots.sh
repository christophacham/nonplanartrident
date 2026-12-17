export WM_PROJECT_DIR=/usr/share/openfoam
for i in slots/??;do
 checkMesh -case "$i" >"$i/check.log" && simpleFoam -case "$i" >"$i/solve.log" || exit 1
done
