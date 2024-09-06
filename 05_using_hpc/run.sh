#!/bin/bash -l

# to queue job: sbatch <scriptfile.sh>
# to check status: squeue -u $USER
# to view logs: tail -f slurm-<jobid>.out
# to cancel job: scancel <jobid>

#SBATCH --job-name=<job_name>
#SBATCH --nodes=1                          # number of nodes
#SBATCH --ntasks=1                         # number of tasks
#SBATCH --ntasks-per-node=1                # number of tasks per node
#SBATCH --gpus-per-task=0                  # number of gpu per task
#SBATCH --cpus-per-task=128                # number of cores per task
#SBATCH --time=00:05:00                    # time (HH:MM:SS)
#SBATCH --partition=cpu                    # partition
#SBATCH --account=<account-code>           # project account
#SBATCH --qos=dev                          # SLURM qos
#SBATCH --mail-user XX
#SBATCH --mail-type FAIL

echo "start"


# This is the most recent Python module on Meluxina, will be different for other systems
module load Python/3.11.3-GCCcore-12.3.0

# Find the path to the repo checkout
if [ -z $SOURCE_DIR ]; then
    echo "Error: Set the SOURCE_DIR env variable to the qiskit section of the quantum repo checkout"; exit 1
fi

VENV_DIR=$SOURCE_DIR/my_venv

# If the environment exists, then use it, otherwise create it first
if [ -d $VENV_DIR ]; then
    echo "Using existing venv environment"
    source $VENV_DIR/bin/activate
else
    echo "Setting up new venv environment"
    python3 -m venv $VENV_DIR
    source $VENV_DIR/bin/activate
    pip install -r $SOURCE_DIR/requirements.txt --no-cache-dir
fi

python3 $SOURCE_DIR/starter_example/run_circuit.py


echo "end"
