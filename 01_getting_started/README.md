# Getting Started

Here is a simple script that runs a 2-qubit bell-state preparation circuit for 100-shots.


If you are in the environment created previously, you can run the example:

```sh
$ python3 launch.py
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

Most of the program and these outputs will be repeated in the following examples. Please next look at [Performance Profiling](/qiskit/profiling)


### Extra Python virtual environment information

To reiterate and give a more in-depth breakdown of the virtual environment setup given previously:

|Command|Description|
|:-|:-|
|`$ python3 -m venv my_venv`|python's -m stands for module, so here we are calling the virtual environment (venv) module to create our environment under the directory `my_venv`  |
|`$ source my_venv/bin/activate`|`source` executes the contents of the file passed to it, in this case `my_venv/bin/activate`, which activates the environment.|
|`$ pip install -r requirements.txt --no-cache-dir`|installs all (`-r`) the packages listed in `requirements.txt` NOTE: `--no-cache-dir` isn't necessary but will reduce the size of the environment|
