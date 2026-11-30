---
tags:
  - Free
catalog:
  name: nsys
  description: Nvidia GPU and CPU profiler
  license_type: Free
  disciplines:
    - Miscellaneous
  available_on:
    - Roihu
---

# nsys: NVIDIA GPU and CPU profiler

## Available

- Roihu-GPU: version depends on the CUDA environment

## License

Usage is possible for both academic and commercial purposes.

## Usage

[NVIDIA Nsight Systems](https://developer.nvidia.com/nsight-systems) is a performance analysis tool for tracing GPU and CPU workloads.
It enables the collection of a timeline of CUDA-related activities, including kernel execution, memory transfers,
memory set and CUDA API calls and events or metrics for CUDA kernels.
The tool is very useful for identifying the high-level bottlenecks, hotspots, and
for determining which kernels should be targeted for more detailed analysis and optimization
with the [Nsight Compute](ncu.md) tool.

Profiling is done in two steps:

1. Collect profiling data by running the application under `nsys` command line tool
2. Analyze the results with `nsys-ui` GUI

To use `nsys`, one needs to first load the CUDA module:

```bash
module load cuda
```

### Collecting profiling data

To collect profiling data, run your application normally via Slurm and prepend your executable with `nsys profile <profiling options>`:

```bash
#SBATCH ...
...

srun nsys profile -t nvtx,cuda -o profile ./my_executable
```

This example collects CUDA and NVTX traces and stores the profiling report in `profile.nsys-rep`.

Profiling introduces some runtime overhead and can generate large report files.
For this reason, it is recommended to profile only a representative part of the
application, for example by running only a small number of time steps or iterations.

`nsys` supports many useful options for controlling which events are traced and when profiling data is collected.
For more details please check the [NVIDIA documentation](https://docs.nvidia.com/nsight-systems/).

### Analyzing the results on the command line

A summary of the profiling results can be inspected on the command line:

```bash
nsys stats profile.nsys-rep
```

### Analyzing the results in a GUI

We recommend analyzing the profiling reports on your local workstation
using a local installation of NVIDIA Nsight Systems. This provides
a more responsive GUI, especially when analyzing large profiling reports.
You do not need to have an NVIDIA GPU on your local workstation to view the reports.

First, check the version of Nsight Systems used to collect the profiling
data on Roihu:

```bash
nsys --version
```

Download and install [NVIDIA Nsight Systems](https://developer.nvidia.com/nsight-systems/get-started)
on your local workstation. Use the same version as or a newer version
than the one used to collect the profiling data.

Copy the profiling report (`profile.nsys-rep`) from Roihu to your
local workstation, for example by running the following command
in a local terminal:

```bash
scp username@roihu-gpu.csc.fi:/scratch/project_2012345/username/profile.nsys-rep .
```

Replace the username and path with your own. For more information,
see our [instructions for moving data](../data/moving/index.md).

Open the downloaded report in the Nsight Systems GUI using
**File > Open**, or launch the GUI from a local terminal
if `nsys-ui` is available in your PATH:

```bash
nsys-ui profile.nsys-rep
```

### Lightweight analysis through X11 forwarding

For short and lightweight analysis of small profiling reports,
the GUI can be launched on a Roihu-GPU login node:

First, connect to Roihu-GPU with X11 forwarding enabled:

```bash
ssh -X <username>@roihu-gpu.csc.fi
```

For more information on setting up X11 forwarding, see our
[SSH instructions for Linux and macOS](../supercomputing/connecting/ssh-unix.md)
and [Windows](../supercomputing/connecting/ssh-windows.md).

Load the CUDA module:

```bash
module load cuda
```

Start the GUI:

```bash
nsys-ui profile.nsys-rep
```

## More information

- [NVIDIA Nsight Systems main documentation](https://developer.nvidia.com/nsight-systems)