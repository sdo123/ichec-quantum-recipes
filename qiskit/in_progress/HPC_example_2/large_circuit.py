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


def define_backend(num_cores, parallel_threshold, use_gpu):
    backend = Aer.get_backend('statevector_simulator')
    if use_gpu:
        backend.set_options(device='GPU')
    backend.set_options(max_parallel_threads=num_cores)
    backend.set_options(statevector_parallel_threshold=parallel_threshold)
    return backend


def run(backend, num_qubits, do_profile):
    qc = qiskit.QuantumCircuit(num_qubits)
    # TODO Maybe set up a more interesting or intensive circuit? I am not sure
    for idx in range(num_qubits):
        qc.h(idx)
    for idx in range(num_qubits - 1):
        qc.cx(idx, idx+1)
    qc.measure_all()

    if do_profile:
        pr = start_profile()

    job = backend.run([qc])

    if do_profile:
        stop_profile(pr)

    result = job.result()
    print_outputs(result)


if __name__ == "__main__":

    parser = argparse.ArgumentParser()
    parser.add_argument('--num_qubits', type=int, default=25,
                        help="Number of qubits to simulate over.")
    parser.add_argument('--num_shots', type=int, default=1,
                        help="Number of shots to simulate.")
    parser.add_argument('--num_cores', type=int, default=0,
                        help="Number of CPU cores to use, \
                            default of 0 uses all available cores.")
    parser.add_argument('--single_circuit_parallel_threshold',
                        type=int, default=14,
                        help="Number of Qubits at which to parallelise \
                            the running of single circuits themselves.")
    parser.add_argument('--use_GPU', action='store_true', dest='use_gpu',
                        default=False,
                        help="If this flag is included, use GPU.")
    parser.add_argument('--profile', action='store_true', dest='do_profile',
                        default=False,
                        help="If this flag is included, profile")

    args = parser.parse_args()
    num_qubits = args.num_qubits
    num_shots = args.num_shots
    num_cores = args.num_cores
    parallel_threshold = args.single_circuit_parallel_threshold
    use_gpu = args.use_gpu
    do_profile = args.do_profile

    backend = define_backend(num_cores, parallel_threshold, use_gpu)

    run(backend, num_qubits, do_profile)
