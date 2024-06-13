#!/usr/bin/python3

import qiskit
from qiskit_aer import Aer

def print_outputs(result):
    # print(result.results) # Prints all information about the experiment, can be overwhelming at first
    counts = result.get_counts()
    print(counts)


def run(num_qubits, num_shots, backend):

    qc = qiskit.QuantumCircuit(num_qubits) # Pass the number of qubits

    # Setup the circuit, in this case bell-state preparation
    qc.h(0) # Hadamard gate on the 0th qubit
    qc.cx(0, 1) # c-not gate on the 0th qubit with the target on the 1st qubit
    qc.measure_all() # measure_all() will automatically creates a barrier before measurement and assigns classical wires, in order, for results
    # See a list of possible gates here: https://docs.quantum.ibm.com/api/qiskit/circuit_library
    
    print(qc)
    '''
                ┌───┐      ░ ┌─┐   
           q_0: ┤ H ├──■───░─┤M├───
                └───┘┌─┴─┐ ░ └╥┘┌─┐
           q_1: ─────┤ X ├─░──╫─┤M├
                     └───┘ ░  ║ └╥┘
        meas: 2/══════════════╩══╩═
                            0  1 
    '''

    # Putting circuits in a python list gives better performance, even when just running a single circuit
    qcs = [qc]

    # The trigger to run the circuit(s)
    job = backend.run(qcs, shots=num_shots) # shots is an optional parameter if you wish to run your circuit(s) multiple times
    
    result = job.result()
    print_outputs(result)



# __name__ == "__main__" is very idiomatic and so is good practice to use
if __name__ == "__main__":
    num_qubits = 2
    num_shots = 100
    backend = Aer.get_backend('statevector_simulator')

    run(num_qubits, num_shots, backend)