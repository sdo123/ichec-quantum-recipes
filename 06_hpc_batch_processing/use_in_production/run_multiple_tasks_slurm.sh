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

# This is to load GNU Parallel, again unique to Meluxina
module load env/staging/2023.1 parallel/20230722-GCCcore-12.3.0

# Find the path to the repo checkout
if [ -z $SOURCE_DIR ]; then
    echo "Error: Set the SOURCE_DIR env variable to the qiskit section of the quantum repo checkout"; exit 1
fi

VENV_DIR="$SOURCE_DIR"/my_venv

if [ -d $VENV_DIR ]; then
    echo "Using existing venv environment"
    source $VENV_DIR/bin/activate
else
    echo "Setting up new venv environment"
    python3 -m venv $VENV_DIR
    source $VENV_DIR/bin/activate
    pip install -r $SOURCE_DIR/requirements.txt --no-cache-dir
fi

commands=commands.txt
dir="$SLURM_SUBMIT_DIR"/"$SLURM_JOB_NAME"_"$(date +"%H:%M:%S")"
mkdir $dir
parallel -a $commands "(date +"%H:%M:%S"; echo "Command for this job was: {}"; eval {}; date +"%H:%M:%S") > "$dir"/job_{#}.out" 


echo "end"
