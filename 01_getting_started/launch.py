#!/usr/bin/python3
import math

import qiskit
from qiskit_aer import Aer


def compare(result, solution):

    """
    Compare the qiskit output to the known solution. In this case we are only
    solving circuits with real amplitude solutions.
    """
    for idx in range(len(solution)):
        assert result[idx].imag == 0.
        assert abs(result[idx].real - solution[idx]) < 1.e-6

def run(qc, solution):

    """
    Run the provided quantum circuit using the qiskit statevector
    backend
    """
    
    print("Input circuit:\n", qc)

    backend = Aer.get_backend("statevector_simulator") 
    job = backend.run(qc)

    result = job.result()
    print("Result:\n", result.data()['statevector'])

    compare(result.data()['statevector'], solution)
 

def run_noop():

    """
    Run a quantum circuit simulation with no operations - this
    just returns the initial state
    """
    print("Simulating no-op circuit")
    num_qubits = 2
    qc = qiskit.QuantumCircuit(num_qubits) 

    run(qc, (1., 0., 0., 0.))

def run_hadamard():

    """
    Run a quantum circuit simulation with a hadamard gate on the 0th qubit
    """
    print("Simulating Hadamard gate")
    num_qubits = 2
    qc = qiskit.QuantumCircuit(num_qubits) 
    qc.h(0)
    
    run(qc, (1./math.sqrt(2.0), 1.0/math.sqrt(2), 0., 0.))

def run_bell():

    """
    Run a quantum circuit simulation with a hadamard and cnot gate
    """
    print("Simulating Bell state preparation")
    num_qubits = 2
    qc = qiskit.QuantumCircuit(num_qubits) 

    qc.h(0)    
    qc.cx(0, 1)

    run(qc, (1.0/math.sqrt(2.0), 0.0, 0.0, 1.0/math.sqrt(2.0)))


if __name__ == "__main__":
    
    run_noop()
    print("------------------")
    run_hadamard()
    print("------------------")
    run_bell()
