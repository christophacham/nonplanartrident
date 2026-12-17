#!/bin/bash
set -e
go() {
  until grep -q '^End' "$1"/flow.log;do sleep 3;done
  sed -i -e "s/endTime 210/endTime $2/" -e "s/writeInterval 30/writeInterval 60/" "$1"/system/controlDict
  podman exec dd-cpap-check bash -c "export WM_PROJECT_DIR=/usr/share/openfoam; cd /cfd/$1; simpleFoam >more.log 2>&1"
}
for k in w110 w60 w160 smooth110 rib110; do go $k 600 & done
go finepipe 420 &
wait
