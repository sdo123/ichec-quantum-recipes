# Meluxina

## Intro
The current supercomputer used by ICHEC is hosted in Luxembourg called Meluxina "LINK TO MELUXINA INFORMATION ON ICHEC SITE?". Moving from the previous supercomputer Kay has brought a notable increase in CPU and GPU node sizes. With the former going from 40 to 128 CPU cores and GPUs from 2 to 4 -- CHECK CHECK CHECK. Along with this, Meluxina tracks your projects work by entire node hours, meaning both using a single core or all 128 cores will bring the same cost to your project's quota. Due to all of this, it is sensible to make effort to use the entire nodes.

## GNU Parallel
In the previous examples, the problem itself could be parallelised due to running a single large or many smaller circuit(s) but as the core counts given to these increase, the reduce in runtime will stagnate. This means that, whilst it could use a lot of the cores, they would not be used efficiently at all. To best use all the cores therefore, we want to run multiple different problems at the same time to "fill up" the node. This is where GNU Parallel comes in.