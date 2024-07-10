# Starter example

`run_circuit.py` is a simple script that runs a 2-qubit bell-state preparation circuit for 100-shots.


If you are in the environment created previously, you can run the example:

```sh
$ python3 run_circuit.py
```

You should see an output like:

```
        ┌───┐      ░ ┌─┐   
   q_0: ┤ H ├──■───░─┤M├───
        └───┘┌─┴─┐ ░ └╥┘┌─┐
   q_1: ─────┤ X ├─░──╫─┤M├
             └───┘ ░  ║ └╥┘
meas: 2/══════════════╩══╩═
                      0  1 

{'00': 52, '11': 48}
```

This shows a visualisation of the circuit and the result counts. 

Most of the program and these outputs will be repeated in the following examples. Please next look at [profiling](/qiskit/profiling_example/)
