# Parser example

This is, again, another slight step forward from the previous example, in using an argument parser, `argparse`. Parsers allow information to be passed to the program at runtime, allowing flexibility in running different jobs.

In this example, it allows the variables `num_qubits` which represents the number of qubits, `num_shots` which represents the number of shots, and `profile` which when included will run the profiler.

## Usage

To run `parsing.py`:

```sh
$ python3 parsing.py --num_qubits 10 --num_shots 100 --profile 
```

Please next look at [parsing on GPU](/qiskit/parsing_gpu/).
