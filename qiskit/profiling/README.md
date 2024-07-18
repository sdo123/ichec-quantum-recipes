# Profiling

## What is cProfile

Profilers are tools which provide breakdowns of how often and for how long sections of the code they are investigating is run.

cProfile is a built-in python profiler which is widely used. It outlines, for every function hit, the function and where it was called `filename:lineno(function)`, how many times it is called `ncalls`, the time spent specifically within that function `tottime`, the cumulative time spent between the function call and exit `cumtime`, and these times divided by the number of calls `percall`. For more information: [cProfile](https://docs.python.org/3/library/profile.html)

It can output this data as a string but also be dumped into a html output, in order to be further used by various software.

## Using Snakeviz

There are many tools to visualise the ouput from cProfile. A simple one is called Snakeviz, included here in requirements.txt, which opens an interactive breakdown of the timings in a browser.

To use, once the script has been run:

```sh
$ snakeviz -s profile.prof 
```

Where `profile.prof` can be replaced by whatever cProfile output you have.

For a full breakdown on how to use the tool: [SnakeViz](https://jiffyclub.github.io/snakeviz/)



Please next look at [Parallelising a Single Circuit](/qiskit/parallelising_single_circuit)