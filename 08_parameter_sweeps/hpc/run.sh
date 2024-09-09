#!/bin/bash -l

#SBATCH --job-name=quantum_param_sweep
#SBATCH --nodes=1                          # number of nodes
#SBATCH --ntasks=1                         # number of tasks
#SBATCH --ntasks-per-node=1                # number of tasks per node
#SBATCH --cpus-per-task=128                # number of cores per task
#SBATCH --time=00:30:00                    # time (HH:MM:SS)
#SBATCH --partition=cpu                    # partition
#SBATCH --account=<YOUR ACCOUNT HERE>      # project account

echo "Start submission script"

module load Python

source .venv/bin/activate

icflow sweep --config $1

echo "End submission script"
