#!/bin/bash -l

#SBATCH --nodes=1                          # number of nodes
#SBATCH --ntasks=1                         # number of tasks
#SBATCH --ntasks-per-node=1                # number of tasks per node
#SBATCH --gpus-per-task=1                  # number of gpu per task
#SBATCH --cpus-per-task=128                # number of cores per task
#SBATCH --time=00:10:00                    # time (HH:MM:SS)
#SBATCH --partition=gpu                    # partition
#SBATCH --account=YOUR_ACCOUNT_HERE        # project account
#SBATCH --qos=default                      # SLURM qos
#SBATCH --job-name=qiskit_recipe_gpu_setup
#SBATCH --mail-user XX
#SBATCH --mail-type FAIL

module load Python

python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt --no-cache-dir
