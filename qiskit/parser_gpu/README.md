# Running parser example on GPUs

Aer is a high performance simulator for quantum circuits written in Qiskit, that includes realistic noise models. [https://github.com/Qiskit/qiskit-aer]

To install Qiskit Aer:

```sh
pip install qiskit-aer
```

To install our GPU supported simulators depending on CUDA versions:

```sh
pip install qiskit-aer-gpu
pip install qiskit-aer-gpu-cu11
```

Both is required in the python virtual environment on Meluxina. First, load the following modules:

```sh
module load env/release/2023.1 CUDA/12.2.0 Apptainer/1.2.4-GCCcore-12.3.0 Python/3.11.3-GCCcore-12.3.0 OpenMPI/4.1.5-NVHPC-23.7-CUDA-12.2.0
```

Then, set up your virtual environment in the job script or interactively on GPU nodes:

```sh
python -m venv venv/.venv
source venv/.venv/bin/activate
pip install --no-cache-dir -r requirements.txt
```

Qiskit Aer provides two backends for Nvidia GPUs: default Nvidia Thrust backend and Nvidia cuQuantum backend.

First import the following component:

```sh
from qiskit_aer import AerSimulator
```

Using default GPU backend of Qiskit Aer:

```sh
backend=AerSimulator(method='statevector', device='GPU’)
```

For large qubits circuits, quantum states are distributed into multiple GPUs. States are divided into chunk and data exchange is done per chunk to save memory space. [https://qiskit.github.io/qiskit-aer/howtos/running_gpu.html]

cuQuantumis enabled by setting ‘cuStateVec_enable=True’

```sh
backend=AerSimulator(method='statevector', device='GPU', cuStateVec_enable=True)
```

## Usage

To run in the python virtual environment::

```sh
source venv/.venv/bin/activate
python3 parsing.py --num_qubits 10 --num_shots 100 --profile 
```
