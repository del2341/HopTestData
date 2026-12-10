#!/bin/bash
# FPLO-dist r2 on an mp compute node already held by a SLURM job (no new sbatch, no srun step):
#   cd <case>; [FPLO_EXPORT_RAW=<dir>] bash run_fplo_node.sh <nranks> <threads>
# DIST=0 (FPLO_DIST_KS unset: one rank per k-point), Intel MPI 2021.7.1 runtime bundled in ~/fplo_eval/dist.
R=$HOME/fplo_eval/dist; I=$R/impi-2021.7.1
export PATH=$I/bin:$PATH LD_LIBRARY_PATH=$I/lib:$I/lib/release:$I/libfabric/lib:$R/iomp:$LD_LIBRARY_PATH FI_PROVIDER_PATH=$I/libfabric/lib/prov
export I_MPI_HYDRA_BOOTSTRAP=fork I_MPI_FABRICS=shm FI_PROVIDER=tcp
BIN=${BIN:-$R/bin/fplo22-dist-r2}
NP=${1:-8}; THR=${2:-1}
export OMP_NUM_THREADS=$THR MKL_NUM_THREADS=$THR MKL_DYNAMIC=false OMP_STACKSIZE=1G OMP_PLACES=cores FPLO_DIAG_THREADS=$THR
unset FPLO_DIST_KS OMP_PROC_BIND
ulimit -s unlimited
mkdir -p +dos; [ -n "$FPLO_EXPORT_RAW" ] && mkdir -p "$FPLO_EXPORT_RAW"   # FPLO does not create it
t0=$(date +%s)
echo "BIN=$BIN node=$(hostname) n=$NP thr=$THR DIST=0 export=${FPLO_EXPORT_RAW:-none} start=$(date)" > out
( while sleep 20; do grep -q ABORT +error 2>/dev/null && { sleep 60; pkill -u $USER -f "$BIN"; break; }; done ) & WD=$!
mpirun -n $NP -ppn $NP $BIN >> out 2>&1; rc=$?
kill $WD 2>/dev/null
echo "rc=$rc wall=$(( $(date +%s) - t0 ))s" | tee run.done
