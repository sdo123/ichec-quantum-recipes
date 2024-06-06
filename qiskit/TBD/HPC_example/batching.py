#!/usr/bin/python3

import argparse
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
    ps.print_stats(40)

    print(s.getvalue())

def define_backend(num_cores, num_parallel_exp, circuit_parallel_threshold):
    backend = Aer.get_backend('statevector_simulator')
    backend.set_options(max_parallel_threads=num_cores)
    backend.set_options(max_parallel_experiments=num_parallel_exp)
    backend.set_options(statevector_parallel_threshold=circuit_parallel_threshold)
    backend.set_options(max_job_size=None)
    return backend

def run(backend, num_qubits, num_circuits):
    qcs = []

    '''
    This is a small example circuit but, for the best performance, you should always put your circuits in a 
    python list, even when running just one.
    '''
    for _ in range(num_circuits):
        qc = qiskit.QuantumCircuit(num_qubits)
        for idx in range(num_qubits):
            qc.h(idx)
        for idx in range(num_qubits - 1):
            qc.cx(idx, idx+1)
        qc.measure_all()
        qcs.append(qc)

    pr = start_profile()

    job = backend.run(qcs)
    job.result()

    stop_profile(pr)

    print(job.result().results)

if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument('--num_qubits', type=int, default=3,
                        help="Number of qubits in the circuit")
    parser.add_argument('--num_circuits', type=int, default=30,
                        help="Number of circuits to analyse")
    parser.add_argument('--num_cores', type=int, default=0,
                        help="Number of cores to use, default of 0 uses all available cores")
    parser.add_argument('--num_parallel_exp', type=int, default=1,
                        help="Number of experiments to run in parallel in qiskit")
    parser.add_argument('--single_circuit_parallelization_threshold', type=int, default=14,
                        help="Number of Qubits at which to parallelise the running of single circuits themselves")
    
    parser.add_argument('--num_gpu', type=int, default=0,
                        help="Number of gpus to use") # UNFINISHED

    args = parser.parse_args()

    backend = define_backend(args.num_cores, args.num_parallel_exp, args.single_circuit_parallelization_threshold)

    run(backend, args.num_qubits, args.num_circuits)
