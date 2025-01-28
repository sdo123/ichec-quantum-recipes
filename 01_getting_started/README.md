# Getting Started

This example shows some basic quantum circuit simulations in Qiskit.


Assuming you have set up your environment according to the top-level Readme, you can run the example with:

```sh
$ python3 launch.py
```

The first example `run_noop` passes a quantum circuit without any operations (gates) to the simulator - so we can check our understanding of the result output format. It returns a `Statevector` array as follows:

``` 
Statevector([1.+0.j, 0.+0.j, 0.+0.j, 0.+0.j], dims=(2, 2))
```

which are the complex amplitudes representing the $|00\rangle$ state, i.e. $\begin{pmatrix}1&0&0&0\end{pmatrix}^\intercal$.

Next we run `run_hadamard` which applies a Hadamard gate to the initial state, returning the state vector:

``` sh
Statevector([0.70710678+0.j, 0.70710678+0.j, 0.        +0.j, 0.        +0.j], dims=(2, 2))
```

or $\begin{pmatrix}\frac{1}{\sqrt{2}} & \frac{1}{\sqrt{2}} & 0 & 0\end{pmatrix}^\intercal$ corresponding to the state $|+0\rangle$.

Finally we run `run_bell` which combines a Hadamard and CNot gate, giving the following state vector:


``` sh
Statevector([0.70710678+0.j, 0.        +0.j, 0.        +0.j, 0.70710678+0.j], dims=(2, 2))
```

or $\begin{pmatrix}\frac{1}{\sqrt{2}} & 0& 0& \frac{1}{\sqrt{2}}\end{pmatrix}^\intercal$.




