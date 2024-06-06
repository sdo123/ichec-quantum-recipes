# Getting started

There are several examples listed here, to create their environments and run them you will need a python interpreter, there are several ways to install on linux/mac/windows, click [here](https://www.python.org/downloads/) for some information.

## Why use an environment

Virtual environments help isolate dependencies, and ensure that, for a particular piece of software, the correct packages (and their versions) are being used.


## Setting up your virtual environment

Once you are in the directory for the example you wish to run, execute the following lines of code:

```sh
$ python3 -m venv my_venv
$ source my_venv/bin/activate
$ pip install -r requirements.txt --no-cache-dir
```

Now you will be in the environment to run that example. It will also be saved under `my_venv` so if you switch to another example you can come back and simply enter:

```sh
$ source my_venv/bin/activate
```

Which will save reinstalling the packages. The environments are not saved in the git repository as they can take up excessive space.

NOTE: we are using python virtual environments here for simplicity, but there are other tools you may be more familiar with i.e., conda

## Examples

There are (hopefully) several examples listed here, each have their own requirements.txt file for you to setup the relevant environment for each. Please go through the examples in the following order:

1. [Starter](/qiskit/starter_example)
2. [Profiling](/qiskit/profiling_example)
3. [More Qubits](/qiskit/parser_example)
4. [High Performance](/qiskit/HPC_example)

## Extra

### Breakdown

Line by line breakdown:

 - `$ python3 -m venv my_venv` python's -m stands for module, so, here, we are calling the virtual environment (venv) module to create our environment under the directory `my_venv`  

 - `$ source my_venv/bin/activate` `source` executes the contents of the file passed to it, in this case `my_venv/bin/activate`, which activates the environment.

 - `$ pip install -r requirements.txt --no-cache-dir` installs all (`-r`) the packages listed in `requirements.txt` NOTE: `--no-cache-dir` isn't necessary but will reduce the size of the environment.
