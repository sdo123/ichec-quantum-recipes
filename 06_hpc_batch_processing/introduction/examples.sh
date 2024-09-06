parallel echo ::: A B C
parallel echo "{} is current value and {#} is current task number" ::: A B C
parallel "sleep {}; echo {#}" ::: 3 2 1