# `commands_generator.py` and configs

## Introduction
The file full of Python script runs that the full jobs expect can be difficult to create and track. To alleviate this you can use a script to generate these files for you. `commands_generatory.py` and the corresponding config files are an example for your use or inspiration for this issue. 

## How to use
You will need to create a configuration file, [example](commands.yaml), which holds the script you are running, and for each parameter you are investigating, its name and all the values for it that you want to run tasks over. The exact form expected for these config files can be seen below.

```sh
script: python3 path/to/your/python/script

parameters:
  - one_of_your_flags: [values_for_this_flag]
  - another_flag: [etc]
```

This config file is then passed via the `--config` flag to `commands_generator.py`, which generates the commands file. The `--config` flag is essential as the file is required, but there is also the `--out_file` flag to allow the name of the commands file to be defined, otherwise it will default to commands.txt.

```sh
$ python3 commands_generator.py --config job1_commands.yaml --out_file job1_commands.txt
```

Please next see [Using GPUs](/qiskit/using_gpu).