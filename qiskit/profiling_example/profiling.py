#!/usr/bin/python3

import qiskit
from qiskit_aer import Aer
import cProfile, pstats, io
from pstats import SortKey


def start_profile():
    pr = cProfile.Profile()
    pr.enable()
    return pr

def stop_profile(pr):
    pr.disable()
    pr.dump_stats("profile.prof")

    s = io.StringIO()
    ps = pstats.Stats(pr, stream=s)
    ps.sort_stats(SortKey.CUMULATIVE)
    ps.print_stats(10)

    print(s.getvalue())


def print_outputs(result):
    # print(result.results)
    counts = result.get_counts()
    print(counts)


def run(num_qubits, num_shots, backend):

    qc = qiskit.QuantumCircuit(num_qubits) 

    qc.h(0) 
    qc.cx(0, 1) 
    qc.measure_all() 
    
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

    qcs = [qc]

    pr = start_profile()

    job = backend.run(qcs, shots=num_shots) 
    
    stop_profile(pr)

    result = job.result()
    print_outputs(result)

    

if __name__ == "__main__":
    num_qubits = 2
    num_shots = 100
    backend = Aer.get_backend('statevector_simulator')

    run(num_qubits, num_shots, backend)
