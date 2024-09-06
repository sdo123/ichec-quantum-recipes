# Using GNU Parallel to run your Python scripts

This section is a suggestion on how you could use Parallel to effectively run multiple tasks of your Python script in parallel. The first step for this is to write all the commands you wish to execute in a file, one command per line. Each of these commands will be one "value" for Parallel to process.

## Explanation

In this example, Parallel is used to execute all the commands in a file simultaneously, providing one CPU core per command.

The general form of the parallel command used is shown below:
```sh
$ parallel -a the_commands_file.txt "(eval {}) > output_{#}.out"
```

There a few things of note going on here, some of them reiteration from before:
|Part of Command|Description|
|:---:|:---|
|-a a_file.txt|The lines of this file will be passed as the values for Parallel to process|
|eval|The line is passed as a string, and so eval is needed to recognise it is a command|
|{}|This will be replaced by the value|
|{#}|This will be replaced by the task umber|
|( ... ) > ...|The brackets around the command(s) show exactly what to put into the output file|

This command is slightly more complex when used below, but the essential core is the same as here.

## Running example scripts

Now with a file containing a list of commands. The `run_multiple_tasks.sh` script can be used. Within this script you should define a name for this job and need to define the file containing the commands. It will first create a directory for the outputs, using this job name and the current date/time, then run all the commands via Parallel. The outputs of these commands will be stored in files named by their task number, which is identical to the line number of that command in the whole list of commands file. The start and end times are also in this file, along with a reiteration of the command being evaluated.

## Slurm Systems

There is another running script for Slurm systems `run_multiple_tasks_slurm.sh`. This is much the same as above, except with the addition of all the surrounding details explained in [Running on Slurm Systems](/qiskit/using_slurm_system) and the job name is the same as the one defined via `#SBATCH --job-name=<name>`.

If you wish to see an example of a script to help make the files full of commands via a parameter sweep, please see the [extension](/qiskit/GNU_parallel/extended/). Otherwise, please go onto [Using GPUs](/qiskit/using_gpu).