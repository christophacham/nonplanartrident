#!/bin/bash
# run an OpenFOAM v1912 command line inside the official container, in run/<case>
case=$1; shift
podman run --rm -v "$PWD/run/$case":/case:Z -w /case docker.io/openfoamplus/of_v1912_centos73 \
  bash -c "source /opt/OpenFOAM/setImage_v1912.sh >/dev/null 2>&1; source /opt/OpenFOAM/OpenFOAM-v1912/etc/bashrc >/dev/null 2>&1; $*"
