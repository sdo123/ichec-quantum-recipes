#!/usr/bin/python3

import qiskit
from qiskit_aer import Aer
import cProfile
import pstats
import io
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
    # print(result.results)
    counts = result.get_counts()
    print(counts)


def define_backend(num_cores, num_parallel_exp, parallel_threshold):
    backend = Aer.get_backend('statevector_simulator')
    backend.set_options(max_parallel_threads=num_cores)
    backend.set_options(max_parallel_experiments=num_parallel_exp)
    backend.set_options(statevector_parallel_threshold=parallel_threshold)
    return backend


def run(backend, num_qubits, do_profile, num_circuits):

    qcs = []

    # Fill a list with copies the same circuit
    for _ in range(num_circuits):
        qc = qiskit.QuantumCircuit(num_qubits)
        for idx in range(num_qubits):
            qc.h(idx)
        for idx in range(num_qubits - 1):
            qc.cx(idx, idx+1)
        qc.measure_all()
        qcs.append(qc)

    if do_profile:
        pr = start_profile()

    job = backend.run(qcs)

    if do_profile:
        stop_profile(pr)

    # result stores all the results from each circuit in order
    result = job.result()
    print_outputs(result)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument('--num_qubits', type=int, default=5,
                        help="Number of qubits to simulate over.")
    parser.add_argument('--num_shots', type=int, default=1,
                        help="Number of shots to simulate.")
    parser.add_argument('--num_circuits', type=int, default=100,
                        help="Number of circuits to simulate.")
    parser.add_argument('--num_cores', type=int, default=0,
                        help="Number of CPU cores to use, default of 0 uses \
                            all available cores.")
    parser.add_argument('--num_parallel_exp', type=int, default=1,
                        help="Number of experiments to run in parallel.")
    parser.add_argument('--single_circuit_parallel_threshold', type=int,
                        default=14,
                        help="Number of Qubits at which to parallelise the \
                            running of single circuits themselves.")

    parser.add_argument('--profile', action='store_true', dest='do_profile',
                        default=False,
                        help="If this flag is included, profile")

    args = parser.parse_args()
    num_qubits = args.num_qubits
    num_shots = args.num_shots
    num_circuits = args.num_circuits
    num_cores = args.num_cores
    num_parallel_exp = args.num_parallel_exp
    parallel_threshold = args.single_circuit_parallel_threshold
    do_profile = args.do_profile

    backend = define_backend(num_cores, num_parallel_exp, parallel_threshold)

    run(backend, num_qubits, do_profile, num_circuits)
