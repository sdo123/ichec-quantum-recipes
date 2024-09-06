job_name=Parallel_Example
commands=commands.txt
dir=./"$job_name"_"$(date +"%H:%M:%S")"
mkdir $dir
parallel -a "$commands" "(date +"%H:%M:%S"; echo "Command for this job is: {}"; eval {}; date +"%H:%M:%S") > "$dir"/job_{#}"
