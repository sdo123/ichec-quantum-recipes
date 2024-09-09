#!/bin/bash -l

#SBATCH --job-name=environment_setup
#SBATCH --nodes=1                          # number of nodes
#SBATCH --ntasks=1                         # number of tasks
#SBATCH --ntasks-per-node=1                # number of tasks per node
#SBATCH --gpus-per-task=0                  # number of gpu per task
#SBATCH --cpus-per-task=1                  # number of cores per task
#SBATCH --time=00:05:00                    # time (HH:MM:SS)
#SBATCH --partition=cpu                    # partition
#SBATCH --account=<YOUR PROJECT ACCOUNT>   # project account
#SBATCH --qos=dev                          # SLURM qos

echo "Start submission script"

module load Python

python -m venv .venv
source .venv/bin/activate
pip install --no-cache-dir icquantum

echo "Finished submission script"
