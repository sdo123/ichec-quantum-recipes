# Parallelising Circuits

## Overview

Here is a simple script that runs multiple iterations of the same circuit in a batch, passed to qiskit in a python list. It has default values but these can be changed by passing certain arguments. Its purpose is to show how qiskit allows parallelisation of "batches" of circuits, using the `max_parallel_threads` and `max_parallel_experiments` backend variables to edit the number of CPU cores to use and the number of these cores to use for executing "batches" in parallel, which defaults to being all available cores.

Also, when running multiple shots, the backend variable `max_parallel_shots` works similarly to `max_parallel_threads` where the former is for parallelising shots, and the latter for circuit "batches". These are not compatible, it seems as though you can only parallelise one or the other, [See here for more info](https://qiskit.github.io/qiskit-aer/stubs/qiskit_aer.AerSimulator.html#:~:text=Additional%20Backend%20Options)

## Using a parser

Included in this example is another slight step forward in using an argument parser, `argparse`. Parsers allow information to be passed to the program at runtime, allowing flexibility in running different jobs. On command-line, they are typically used by putting flags followed by corresponding values. The only exception in this example is the `--profile` flag which acts as a boolean where just its inclusion will enable profiling.

```sh
$ python3 launch.py --flag value
```

The flags available in this example:
|Flag|Description|Default Value|
|:---|:---:|:---:|
|num_qubits|Number of qubits in the circuit|3|
|num_circuits|Number of circuits to analys|30|
|num_cores|Number of cores to use, default of 0 uses all available cores|0|
|num_parallel_exp|Number of experiments to run in parallel in qiskit|1|
|profile|Enables profiling with cProfile|False|


Please next look at [Running on HPC/Slurm Systems](/qiskit/using_slurm_system).
