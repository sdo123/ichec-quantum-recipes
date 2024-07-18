# Using Modern HPC System

This section covers a script that could be used to run the [starter example](../starter_example) on a Slurm/HPC system. To run on ICHEC's current interim service HPC system, Meluxina, you will need an enabled project, see ICHEC's [Quick Start Guide](https://ichec.github.io/interim-service/interim-service.html).

## SBATCH Settings

There are a huge amount of `SBATCH` settings at the top of the script. Only three settings: `--acount`, `--time` and `--qos` are essential and the job will not be submitted without them. The rest are useful to have and defining them will mean you have more idea of how your job is being run. For Meluxina, information into all of these is available on the [Meluxina site](https://docs.lxp.lu/first-steps/handling_jobs/).

```sh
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
```

## Modules

Software packages are typically available via the `module` system. Here, Python is needed and so its module is loaded. 

```sh
# This is the most recent Python module on Meluxina, will be different for other systems
module load Python/3.11.3-GCCcore-12.3.0
```

You can use `$ module avail` to view all available modules, on Meluxina you will need to do this on a compute node, or you can see a list of these modules [online](https://docs.lxp.lu/first-steps/software_env/).


## SOURCE_DIR

For the job to work it expects an environment variable, `SOURCE_DIR`, to be created. This should be the path to your copy of the qiskit section of this repo checkout, see below.

```sh
$ export SOURCE_DIR="path/to/quantum/qiskit/"
```

This is essential as depending on relevant paths within the repository is unsustainable.

```sh
if [ -z $SOURCE_DIR ]; then
    echo "Error: Set the SOURCE_DIR env variable to the qiskit section of the quantum repo checkout"; exit 1
fi
```

## Creating Environment

The script checks if the environment already exists, if not, it will setup the environment as part of the job.

```sh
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
```

On Meluxina, the login nodes do not have access to the modules and so the environments need to be created on the compute nodes. This can also be done in an interactive or specific job but it is integrated into the running script here for simplicity.

## Running the Script

Finally, the script is run as you would on a local command-line, with the specific Python script being defined from the path relative to `SOURCE_DIR`.

```sh
$ python3 $SOURCE_DIR/starter_example/run_circuit.py
```

## Viewing Outputs

Any stdout, i.e., prints, will be put into a `slurm` output file which will look like `slurm-<jobid>.out`. This file will be placed in the directory the job was submitted from. If the Script has outputs to files within itself, these will be done as though the script was run from that same directory.

Please next see [Batch HPC Tasks](/qiskit/GNU_parallel).