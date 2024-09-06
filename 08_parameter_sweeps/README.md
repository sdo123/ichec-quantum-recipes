# Benchmarking

# WORK IN PROGRESS #

THIS SECTION IS A WORK IN PROGRSS - IT IS NOT READY FOR USE YET

This section has some notes and scripts for benchmarking quantum circuit simulations with Qiskit.

The benchmarking scripts require a Python interpreter and (optional) GPU studies require an NVIDIA GPU and CUDA 12.

# Running Locally #

To install dependencies do:

```sh
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

To simulate a single circuit type from the benchmark collection do:

```sh
python launch.py --circuit sample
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
program: "launch.py"  

parameters:
    num_qubits: [16, 20]
    num_circuits: 50
    num_iters: 1
    parallelization_threshold: 21
    run_timer: True
    circuit: ["sample", "mqtbench:ae",
                "mqtbench:dj", 
                "mqtbench:ghz", 
                "mqtbench:graphstate",
                "mqtbench:grover-noancilla", 
                "mqtbench:grover-v-chain"]
```

The launch `program` or script should be in the system `PATH`. Listed parameters are passed as command line arguments to the `program` in the form `--key value`. Parameter value lists are expanded such that there is a program launch for each combination of values in the list. In the above example the `circuit` with label `ae` will run with `16` and `20` qubits. Followed by circuit `sample` with the same. The circuit labels are namespaced according to their collection, eg. [mqtbench](https://github.com/cda-tum/mqt-bench). Circuits without namespaces are built in to this library.

We launch the benchmark parameter sweep with:

``` shell
icflow sweep --config my_config.yaml
```

which will produce results in: 



## HPC

To run on a HPC system we use two slurm submission scripts. The first sets up the runtime environment and needs to only be run once. The second submits the benchmark job.

The scripts expect two environment variables:

```sh
export SOURCE_DIR='path/to/git/repo/checkout'
export VENV_DIR='desired/python_virtual_environment/location'
```

To set up the runtime environment run the following once:

```sh
sbatch hpc/setup.sh
```

To run `launch.py` with default parameters do:

```sh
sbatch hpc/run.sh 
```

### GPU

To run with GPUs with you can set up the environment with:

``` sh
sbatch hpc/setup_gpu.sh
```

and run with:

``` shell
sbatch hpc/run_gpu.sh
```

See [here](https://git.ichec.ie/performance/recipes/quantum/-/tree/main/qiskit/parser_gpu?ref_type=heads) for more information about using GPUs with Qiskit.
