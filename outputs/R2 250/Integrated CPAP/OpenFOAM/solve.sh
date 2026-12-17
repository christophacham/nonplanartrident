#!/bin/bash
set -e
export WM_PROJECT_DIR=/usr/share/openfoam
cd /cfd/"$1"
checkMesh >check.log 2>&1
simpleFoam >flow.log 2>&1
