#!/bin/bash -l

# SLURM training job script
# to queue job: sbatch <scriptfile.sh>
# to check status: squeue -u $USER
# to view logs: tail -f slurm-<jobid>.out
# to cancel job: scancel <jobid>

#SBATCH --job-name=dqul_setup_gpu
#SBATCH --nodes=1                          # number of nodes
#SBATCH --ntasks=1                         # number of tasks
#SBATCH --ntasks-per-node=1                # number of tasks per node
#SBATCH --gpus-per-task=1                  # number of gpu per task
#SBATCH --cpus-per-task=128                # number of cores per task
#SBATCH --time=00:05:00                    # time (HH:MM:SS)
#SBATCH --partition=gpu                    # partition
#SBATCH --account=p200472                  # project account
#SBATCH --qos=default                          # SLURM qos
#SBATCH --mail-user XX
#SBATCH --mail-type FAIL


echo "start"

module load Python/3.11.3-GCCcore-12.3.0

# Find the path to the DQUL repo checkout
if [ -z $SOURCE_DIR ]; then
    echo "Error: Set the SOURCE_DIR env variable to your dqul checkout"; exit 1
fi

# Find the path to the DQUL Python virtual environment
if [ -z $VENV_DIR ]; then
    echo "Error: Set the VENV_DIR env variable to your desired venv directory"; exit 1
fi

source $VENV_DIR/bin/activate

python3 $SOURCE_DIR/applications/quantum_simulations/sample_batching.py


echo "end"
