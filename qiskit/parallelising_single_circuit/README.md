# Parallelising a single circuit

# Overview

The example here is focussed on computing a single circuit with a large qubit count and parallelising said circuit over multiple CPU cores. This is done using the `max_parallel_threads` and `statevector_parallel_threshold` backend variables. The former again controls the number of CPU cores to use, and the latter is the number of qubits in a circuit above which to enable this form of parallelisation.

The flags available in this example:
|Flag|Description|Default Value|
|:---|:---:|:---:|
|num_qubits|Number of qubits in the circuit|25|
|num_cores|Number of cores to use, default of 0 uses all available cores|0|
|single_circuit_parallel_threshold|Number of Qubits above which to parallelise the running of single circuits themselves|14|
|profile|Enables profiling with cProfile|False|

Please next see [Processing Circuit Batches](/qiskit/parallelising_circuits).