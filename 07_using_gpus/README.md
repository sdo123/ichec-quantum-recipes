# Running on GPUs

This example uses the [Qiskit Aer](https://github.com/Qiskit/qiskit-aer) quantum circuit simulator to simulate a trivial circuit using GPUs on a HPC cluster with Python.

## Running Locally ##

If you want to run locally on a system with CUDA>=12 available you can set up a python virtual environment and install the example requirements as collected in the accompanying `requirements.txt` file:

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

You can then run the example:

``` sh
python3 using_gpu.py --num_qubits 25
```

If you inspect the `using_gpu.py` file you will see that a `GPU` backend is being explicitly requested. You can use the default GPU backend of Qiskit Aer:

```sh
backend=AerSimulator(method='statevector', device='GPU’)
```

Qiskit Aer provides two backends for Nvidia GPUs: default Nvidia Thrust backend and Nvidia cuQuantum backend. For large qubits circuits, quantum states are distributed into multiple GPUs. States are divided into chunk and data exchange is done per chunk to save memory space. [https://qiskit.github.io/qiskit-aer/howtos/running_gpu.html]

cuQuantumis enabled by setting ‘cuStateVec_enable=True’

```sh
backend=AerSimulator(method='statevector', device='GPU', cuStateVec_enable=True)
```

## Running on HPC ##

Since we need to run on a compute node to load the Python module and install packages we will run two jobs. The first will set up the Python environment for the problem - which needs to only be run once:

``` sh
sbatch setup_gpu.sh
```

and the second will run the actual job once that completes:

``` sh
sbatch run_gpu.sh
```

Note: you will need to update each of the slurm launch scripts to include your project account id.


## Troubleshooting ##

Note there is a known issue with Qiskit finding an NVIDIA JIT library when running in a virtual environment. https://github.com/Qiskit/qiskit-aer/issues/2194 The current workaround is to make sure that the virtual environment site package is at the front of your library load path, e.g. something like:

``` sh
export LD_LIBRARY_PATH=/`pwd`/.venv/lib64/python3.11/site-packages/nvidia/nvjitlink/lib/:$LD_LIBRARY_PATH
```

The HPC sample script handles this for you.
