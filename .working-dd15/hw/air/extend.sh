set -e
for k in B1 H1;do
 until grep -q '^End' "$k/flow.log";do sleep 3;done
 sed -i 's/endTime 240/endTime 640/;s/purgeWrite 3/purgeWrite 6/' "$k/system/controlDict"
 podman exec -d hw-r2flow bash -c "export WM_PROJECT_DIR=/usr/share/openfoam; simpleFoam -case $k >$k/extra.log 2>&1"
done
