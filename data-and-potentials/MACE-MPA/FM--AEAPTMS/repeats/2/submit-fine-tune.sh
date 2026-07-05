#!/bin/bash

module load cuda
export CUDA_HOME=/usr/local/cuda
export PATH=$CUDA_HOME/bin:$PATH
export LD_LIBRARY_PATH=$CUDA_HOME/lib64:$LD_LIBRARY_PATH
export CUDA_VISIBLE_DEVICES=1

conda activate graph-pes_env

sleep 3000
cd /u/vld/magd5247/MACE-PV-25/MACE-PV-hybrid/fine-tuning-MACE-MP/AEAPTMS-surface-module/database-compare/MACE-MPA/iter3-only-AEAPTMS/repeats/2
graph-pes-train fine-tune.yaml mp0.yaml

