#!/usr/bin/python3
# Plot two counts in the same figure with legends and colors specified.
 
import qiskit
from qiskit_aer import Aer
import cProfile, pstats, io
from pstats import SortKey
import argparse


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
    print(result.results)
    counts = result.get_counts()
    print(counts)



def run(num_qubits, num_shots, do_profile, backend):

    qc = qiskit.QuantumCircuit(num_qubits) 

    for q in range(num_qubits):
        qc.h(q) 
    for q in range(num_qubits-1):
        qc.cx(q, q+1) 
    qc.measure_all() 
    
    print(qc)
    
    if do_profile:
        pr = start_profile()

    job = backend.run([qc], shots=num_shots) 
    
    if do_profile:
        stop_profile(pr)

    result = job.result()
    print_outputs(result)

if __name__ == "__main__":

    parser = argparse.ArgumentParser()

    parser.add_argument('--num_qubits', type=int, default=10,
                        help="Number of qubits to simulate over.")
    
    parser.add_argument('--num_shots', type=int, default=100,
                        help="Number of shots to simulate.")
    
    # Whilst the above two are fairly straighforward, you can also use flags that do not assign a value but their inclusion/exclusion can be seen as a boolean
    parser.add_argument('--profile', action='store_true', dest='do_profile', default=False,
                        help="If this flag is included, profile")

    args = parser.parse_args()

    num_qubits = args.num_qubits
    num_shots = args.num_shots
    do_profile = args.do_profile
    backend = Aer.get_backend('statevector_simulator')

    run(num_qubits, num_shots, do_profile, backend)


