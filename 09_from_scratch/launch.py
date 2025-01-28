import logging
import math

import numpy as np

class Operator:

    def __init__(self):
        self.op_type = ""
        self.qubit_ids = []

    def get(self):
        return np.ones((2, 2), dtype=complex)


class XGate(Operator):

    def __init__(self, qubit_id: int):
        self.qubit_ids = [qubit_id]
        self.op_type = "X"

    def get(self):
        return np.array([[0. + 0.j, 1. + 0.j],
                         [1. + 0.j, 0. + 0.j]])

class YGate(Operator):

    def __init__(self):
        self.op_type = "Y"

    def get(self):
        return np.array([[0. + 0.j, 0. - 1.j],
                         [0. + 1.j, 0. + 0.j]])


class HGate(Operator):

    def __init__(self, qubit_id: int):
        self.qubit_ids = [qubit_id]
        self.op_type = "H"

    def get(self):
        return (1.0/np.sqrt(2)) * np.array([
            [1. + 0.j, 1. + 0.j],
            [1. + 0.j, -1. + 0.j]])

class CNotGate(Operator):

    def __init__(self, qubit_ids: list[int]):
        self.op_type = "CNot"
        self.qubit_ids = qubit_ids

    def get(self):
        return np.array([[1., 0., 0., 0.],
                         [0., 1., 0., 0.],
                         [0., 0., 0., 1.],
                         [0., 0., 1., 0.]], dtype=complex)


class Measure(Operator):

    def __init__(self, qubit_id):
        self.op_type = "Measure"
        self.qubit_ids = [qubit_id]
        
class OperatorSlice():

    def __init__(self):
        self.operators = []
    

class Circuit:

    def __init__(self, num_qubits: int):
        self.num_qubits = num_qubits
        self.slices = []
        self.operators = []
        self.state = None

    def x(self, qubit_id: int):
        self.operators.append(XGate(qubit_id))
        
    def h(self, qubit_id: int):
        self.operators.append(HGate(qubit_id))

    def cx(self, qubit_0: int, qubit_1: int):
        self.operators.append(CNotGate([qubit_0, qubit_1]))

    def measure_all(self):
        for idx in range(num_qubits):
            self.operators.append(Measure(idx))


class Simulator:

    def run(self, circuit: Circuit):

        if circuit.num_qubits == 0:
            return

        # Inialize to |00...> state
        state = np.zeros(2**circuit.num_qubits, dtype=complex).T
        state[0] = 1.0

        # Apply each gate in succession
        for op in circuit.operators:

            if len(op.qubit_ids) == 1:
                id0 = op.qubit_ids[0]
                result = op.get() @ (np.array([state[2*id0],
                                               state[2*id0+1]]).T)
                state[2*id0] = result[0]
                state[2*id0+1] = result[1]
            elif len(op.qubit_ids) == 2:
                id0 = op.qubit_ids[0]
                id1 = op.qubit_ids[1]
                result = op.get() @ (np.array([state[2*id0],
                                               state[2*id0+1],
                                               state[2*id1],
                                               state[2*id1+1]]).T)
                state[2*id0] = result[0]
                state[2*id0+1] = result[1]
                state[2*id1] = result[2]
                state[2*id1+1] = result[3]

        return state


def compare(result, solution):

    """
    Compare the qiskit output to the known solution. In this case we are only
    solving circuits with real amplitude solutions.
    """
    for idx in range(len(solution)):
        assert result[idx].imag == 0.
        assert abs(result[idx].real - solution[idx]) < 1.e-6

def run(qc, solution):

    logging.info("Starting simulation")

    simulator = Simulator()
    result = simulator.run(qc)
    print(result)

    compare(result, solution)

    logging.info("Finished simulation")

    
def run_noop():

    print("Running noop circuit")
    qc = Circuit(2)
    run(qc, (1., 0., 0., 0.))

        
def run_hadamard():

    print("Running hadamard circuit")
    qc = Circuit(2)
    qc.h(0)
    run(qc, (1./math.sqrt(2.0), 1./math.sqrt(2.0), 0., 0.))

    
def run_bell():

    print("Running bell circuit")
    qc = Circuit(2)
    qc.h(0)
    qc.cx(0, 1)

    run(qc, (1.0/math.sqrt(2.0), 0.0, 0.0, 1.0/math.sqrt(2.0)))


if __name__ == "__main__":
    
    run_noop()
    print("------------------")
    run_hadamard()
    print("------------------")
    run_bell()
