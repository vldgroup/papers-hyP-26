#!/bin/bash
 
#SBATCH --job-name=vasp_aimd
#SBATCH --nodes=1
#SBATCH --tasks-per-node=128
#SBATCH --cpus-per-task=1
#SBATCH --time=24:00:00
 
# Replace [budget code] below with your project code (e.g. t01)
#SBATCH --account=e89-oxc
#SBATCH --partition=standard
#SBATCH --qos=standard
 
# Load the VASP module
module load vasp/6/6.5.0
 
# Avoid any unintentional OpenMP threading by setting OMP_NUM_THREADS
export OMP_NUM_THREADS=1
 
# Launch the code.
srun --distribution=block:block --hint=nomultithread vasp_std