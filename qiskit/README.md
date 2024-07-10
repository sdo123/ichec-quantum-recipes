# Getting started

There are several examples listed here, to both create the environment for and run them you will need a python interpreter. There are several ways to install python on linux/mac/windows, click [here](https://www.python.org/downloads/) for some setup information.

## Why use an environment

Virtual environments help isolate dependencies and ensure that, for a particular piece of software, the correct packages (and their versions) are being used.


## Setting up your virtual environment

Once you have a python interpreter you can create the environment for these examples here by creating a document containing all the python packages required, `requirements.txt`, and then executing the following commands:

```sh
$ python3 -m venv my_venv
$ source my_venv/bin/activate
$ pip install -r requirements.txt --no-cache-dir
```

Now you will be in the environment to run the examples, you can also continue to `pip install` packages as normal. This environment is entirely saved under `my_venv` so if you have done this and come back at another point you can simply reactivate the environment:

```sh
$ source my_venv/bin/activate
```

Which will save reinstalling the packages. The environment is not saved in the git repository as they can take up excessive space.

NOTE: we are using the venv module for our virtual environment here for simplicity, but there are other tools you may be more familiar with i.e., conda

## Examples

There are several examples listed here. Please go through the examples in the following order:

1. [Starter](/qiskit/starter_example)
2. [Using a profiler](/qiskit/profiling_example)
3. [Passing parameters](/qiskit/parser_example)
3. [Passing parameters on GPUs](/qiskit/parser_gpu)
5. [UNFINISHED-High Performance/parallelism](/qiskit/in_progress/HPC_example)

## Extra

### Breakdown

 - `$ python3 -m venv my_venv` python's -m stands for module, so here we are calling the virtual environment (venv) module to create our environment under the directory `my_venv`  

 - `$ source my_venv/bin/activate` `source` executes the contents of the file passed to it, in this case `my_venv/bin/activate`, which activates the environment.

 - `$ pip install -r requirements.txt --no-cache-dir` installs all (`-r`) the packages listed in `requirements.txt` NOTE: `--no-cache-dir` isn't necessary but will reduce the size of the environment.
