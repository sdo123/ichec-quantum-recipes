# Introduction

[GNU Parallel](https://www.gnu.org/software/parallel/) is a command-line tool that allows jobs to be executed in parallel. These jobs can vary from single commmands to full scripts.

Modern HPC systems have large core counts in their nodes and typically track your projects work by entire node hours. The means that both using a 1 or all available CPU core(s) on a node will bring the same cost to your project's quota. Due to all of this, it is sensible to make effort to best utilise the entire nodes. 

In the previous examples, the problem itself could be parallelised due to running a single large or many smaller circuit(s) but as the core counts given to these increase, the reduce in runtime will stagnate. This means that, whilst it could use a lot of the cores, they would not be used efficiently at all. To best use all the cores therefore, we want to run multiple different problems at the same time to "fill up" the node. This is where GNU Parallel comes in as a tool to run different commands simultaneously.

## Installation

Parallel is available in many package managers (e.g. brew, apt etc.) and general installation information is available on the GNU site: [Official Downloads](https://www.gnu.org/software/parallel/#:~:text=cat%20%7C%20bash.-,Download,-Stable%20source%20releases). Without access to root/sudo (as is typically the case on a HPC node) if it is not available as a module it may need to be built from source.

### Building from source

We can use the command line on the login node to install Parallel on HPC systems (non-root/sudo machines):

```sh
$ wget https://ftpmirror.gnu.org/parallel/parallel-latest.tar.bz2
$ tar -xvf parallel-latest.tar.bz2
$ cd parallel-<latest_version_date>
$ ./configure --prefix $HOME/path/to/desired/location && make && make install
```

Then, we need to manually add the `bin` within this to our path. 

```sh
$ export PATH=$PATH:$HOME/specified/location/bin
```

It is important to highlight that the `...=\$PATH:...` is crucial here so that you are extending your path, not overwriting it.

To save doing this every time you login, you should add this line to the end of your `~/.bashrc` file. 

## How to use

Parallel is a flexible tool that can be used in many ways and the very start of using the tool is shown here, please see [the man page](https://www.gnu.org/software/parallel/man.html#examples) and [examples](https://www.gnu.org/software/parallel/parallel_examples.html#) for a greater breakdown. 

### First case
Simply put, Parallel takes a set of values, and runs multiple iterations of the same command with a different one of these values simultaneously. The simplest syntax for this is passing variables to Parallel on command-line.

```sh
$ parallel echo ::: A B C
>> A
>> B
>> C
```

To mention it earlier rather than later, an incredibly useful flag Parallel provides is `--dryrun`. This will print the command Parallel has parsed instead of running it. This is a great debugging tool and is the first step whenever something is not behaving as expected.

```sh
$ parallel --dryrun echo ::: A B C
>> echo A
>> echo B
>> echo C
```

### More complex commands
Then to allow complex commands to be processed, Parallel replaces certain strings with specific variables. The full set of these can be seen [here](https://www.gnu.org/software/parallel/man.html#examples:~:text=Use%20env_parallel.-,%7B%7D,-Input%20line) but a couple of key ones can be seen below.

|String|Replacement|
|:---:|:---|
|{}|The current value being passed|
|{#}|The current task number|

Please see the below two example to see how to use these.

```sh
$ parallel echo "{} is current value and {#} is current task number" ::: A B C
>> A is current value and 1 is current task number
>> B is current value and 2 is current task number
>> C is current value and 3 is current task number
```

```sh
$ parallel "sleep {}; echo {#}" ::: 3 2 1
>> 3
>> 2
>> 1
```

Here we can see that task 3, which sleeps for 1 second finishes first as we expect. It also highlights with both the `sleep` and `echo` that multiple commands can be processed within the same task by surrounding everything to be run by parallel in quotes.

### Taking values from a file

You can also pass a file which will pass each line as a separate variable to the `parallel` command. This can be done a couple of ways but using the `-a` flag followed by the file of values is a simple method.
```sh
$ parallel -a values.txt echo {}
```
When passing values from a file, if a line contains a space the entire line will be passed as a single string. This is important to note if you try to pass arguments to a Python script for example, argparse will see the 'value' as a single argument. Again, using the `--dryrun` flag is always a good first step before running any big jobs.

### Running Python

As Python is just another command it can be used as above.

```sh
$ parallel --dryrun "python3 {}" ::: script_1.py script_2.py script_3.py 
>> python3 script_1.py
>> python3 script_2.py
>> python3 script_3.py
```

Please next see Parallel's use in [Production](/qiskit/GNU_parallel/use_in_production/).