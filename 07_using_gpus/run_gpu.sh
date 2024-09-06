#!/bin/bash -l

#SBATCH --nodes=1                          # number of nodes
#SBATCH --ntasks=1                         # number of tasks
#SBATCH --ntasks-per-node=1                # number of tasks per node
#SBATCH --gpus-per-task=2                  # number of gpu per task
#SBATCH --cpus-per-task=128                # number of cores per task
#SBATCH --time=00:10:00                    # time (HH:MM:SS)
#SBATCH --partition=gpu                    # partition
#SBATCH --account=YOUR_ACCOUNT_HERE        # project account
#SBATCH --qos=default                      # SLURM qos
#SBATCH --job-name=qiskit_recipe_gpu_run
#SBATCH --mail-user XX
#SBATCH --mail-type FAIL


module load Python CUDA/12.2.0
source .venv/bin/activate

# See Qiskit defect https://github.com/Qiskit/qiskit-aer/issues/2194
# to explain below library path override
export LD_LIBRARY_PATH=/`pwd`/.venv/lib64/python3.11/site-packages/nvidia/nvjitlink/lib/:$LD_LIBRARY_PATH

python3 using_gpu.py --num_qubits 25
