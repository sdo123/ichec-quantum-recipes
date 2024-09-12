# Benchmarking

This section has some notes and scripts for benchmarking quantum circuit simulations with Qiskit.

The benchmarking scripts require a Python interpreter and (optional) GPU studies require an NVIDIA GPU and CUDA 12.

# Running Locally #

To install ICHEC's quantum circuit benchmark library do:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install icquantum
```

To simulate a single circuit type from the benchmark do:

```sh
icquantum benchmark --circuit sample
```

Where `sample` is the name of a particular circuit in the benchmark. By default this will produce a file `quantum_simulation.json` with simulation results, which will look something like:

```json
{
    "results": {},
    "state": "finished",
    "start_time": 1725613853.022178,
    "end_time": 1725613853.024439,
    "circuit_label": "sample",
    "num_circuits": 1,
    "num_iters": 1,
    "num_qubits": 5,
    "backend": {
        "num_cores": 0,
        "num_parallel_exp": 1,
        "parallel_threshold": 14,
        "library": "qiskit_aer",
        "library_version": "1.1.2",
        "use_gpu": false,
        "library_backend": "statevector_simulator"
    }
}
```

Append the `--help` flag for available command line options.

To run a benchmark over multiple circuit types and simulation settings we can use the 'parameter sweep' functionality in the ICHEC `icflow` library. The parameters we will sweep over are defined in a `yaml` file, such as the following example:

``` yaml
title: "my_benchmark"
program: "icquantum benchmark"  

parameters:
    num_qubits: [2, 4, 6, 8, 10]
    num_circuits: 30
    num_iters: 1
    parallelization_threshold: 21
    circuit: ["sample", 
                "mqtbench:ae",
                "mqtbench:dj", 
                "mqtbench:ghz", 
                "mqtbench:graphstate"]
```

Listed parameters are passed as command line arguments to the `program` in the form `--key value`. Parameter value lists are expanded such that there is a program launch for each combination of values in the list. In the above example the `circuit` with label `mqtbench:ae` will run with `16` and `20` qubits. Followed by circuit `sample` with the same. The circuit labels are namespaced according to their collection, eg. [mqtbench](https://github.com/cda-tum/mqt-bench). Circuits without namespaces are built in to the `icquantum` library.

We launch the benchmark parameter sweep with:

``` shell
icflow sweep --config sample_config.yaml
```

This will create a directory `sweep_{title}_{timestamp}` where `title` is provided in the config and `timestamp` is the launch time. This directory will contain a directory for each task (combination of input parameters) with name `task_{task_id}` where `task_id` is a unique identifier for the task.

Each task directory will contain the following files:

* `quantum_simulation.json`: Results of the quantum simulation, input parameters and runtime
* `task.json`: Details of the computational task, including id, launch settings and status
* `task_stdout.txt`, `task_stderr.txt`: Capture of the task's stdout and stderr streams

You can then run a post-processing script over the sweep directory to collate and compare results of the tasks.

```sh
icquantum benchmark_postprocess --result_dir path/to/sweep_{title}_{timestamp}
```

This will create a "Simulation Time vs Number of Qubits" plot for all the circuits in the sweep that is placed inside the sweep directory.

[!image](sample_plot.svg)

This will soon also take in a config script to format the plot, but this is still a work in progress.

# Running on HPC

To run on a HPC system we use two slurm submission scripts. The first sets up the runtime environment and needs to only be run once. The second submits the benchmark job.

To set up the runtime environment run the following once:

```sh
sbatch hpc/setup.sh
```

To run launch the benchmark do:

```sh
sbatch hpc/run.sh sample_config.yaml
```

## GPU ##

WORK IN PROGRESS - GPU SUPPORT IS STILL BEING TESTED

To run with GPUs with you can set up the environment with:

``` sh
sbatch hpc/setup_gpu.sh
```

and run with:

``` shell
sbatch hpc/run_gpu.sh
```

See [here](https://git.ichec.ie/performance/recipes/quantum/-/tree/main/qiskit/parser_gpu?ref_type=heads) for more information about using GPUs with Qiskit.
