# ICHEC quantum computing recipes

This is a collection of small examples to help get started running quantum simulations on ICHEC systems.

## Getting Started

All examples require a Python interpreter. In addition we recommend installing dependencies in a 'Python virtual evironment'. You can do so as follows:

```sh
$ python3 -m venv .venv
$ source .venv/bin/activate
$ pip install -r requirements.txt
```
## Examples

The examples below gradually increase in complexity - starting with running some small circuits locally, through to running a parallelized parameter sweep on a HPC cluster.

1. [Getting Started](/01_getting_started): Introducing quantum circuit simulation with Qiskit.
2. [Performance Profiling](/02_profiling): Explaining how to profile Python code with cProfile and understand the outputs.
3. [Parallelisation](/03_parallelisation): Using Qiskit's built in statevector backend options to parallelise simulations of a single circuit.
4. [Batch Processing](/04_batch_processing): Using Qiskit's built in statevector backend options to parallelise a Python list of circuits.
5. [Running on HPC/Slurm Systems](/05_using_hpc): Setting up and running jobs on a typical hpc/slurm system.
6. [Batch HPC Tasks](/06_hpc_batch_processing): Running multiple jobs simultaneously to maximise use of resources.
7. [Using GPUs](/07_using_gpus): Running single circuit parallelisations on the GPU
8. [Parameter Sweeps](/08_parameter_sweeps): Performing parameter sweeps

## Contact

If you have any related questions, please contact: 

* `benjamin.collingwood@ichec.ie`
* `james.grogan@ichec.ie`

## License

Copyright (C) 2024 ICHEC

This program is free software: you can redistribute it and/or modify
it under the terms of the GNU General Public License as published by
the Free Software Foundation, either version 3 of the License, or
(at your option) any later version.

This program is distributed in the hope that it will be useful,
but WITHOUT ANY WARRANTY; without even the implied warranty of
MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
GNU General Public License for more details.

You should have received a copy of the GNU General Public License
along with this program.  If not, see <https://www.gnu.org/licenses/>.
