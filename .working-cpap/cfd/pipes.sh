#!/bin/bash
set -e
export OPENBLAS_NUM_THREADS=1
do_pipe(){
 python pipe.py "$@" && podman exec dd-cpap-check bash solve.sh "$1"
}
do_pipe smooth110 110 0 10 &
do_pipe w110 110 .25 10 &
do_pipe w60 60 .25 10 &
do_pipe w160 160 .25 10 &
do_pipe rib110 110 .55 10 &
do_pipe finepipe 110 .25 16 &
wait
