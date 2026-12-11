---
tags:
  - Free
catalog:
  name: Scalasca
  description: Performance profiler for parallel programs
  disciplines:
    - Miscellaneous
  license_type: Free
  unchecked: true
  available_on:
    - Roihu
---

# Scalasca

[Scalasca](https://www.scalasca.org/) is an open-source software tool
that supports the performance optimization of parallel programs by
measuring and analyzing their runtime behavior via event traces. The analysis
identifies potential performance bottlenecks - in particular those
concerning communication and synchronization - and offers guidance in
exploring their causes.

Scalasca supports applications using MPI, OpenMP, POSIX threads and hybrid
MPI+OpenMP or MPI+Pthreads parallelization. On Roihu-GPU, Score-P can also
profile CUDA applications, although Scalasca's trace analysis is limited to
host-side events.

For general-purpose profiling and CUDA performance measurements, see also
[TAU](./tau.md).

## Available

* Roihu-CPU: 2.6.2
* Roihu-GPU: 2.6.2

## License

Usage is possible for both academic and commercial purposes.

## Usage

Using Scalasca involves three steps:

1. Instrumentation
2. Execution measurement collection & analysis
3. Analysis report examination

### Loading the modules

=== "Roihu-CPU"

    Scalasca can be loaded in the default module environment:

    ```bash
    module load scalasca
    ```

=== "Roihu-GPU"

    Scalasca is built with GCC 15.2.0 and CUDA 13.0.2. Load the modules with:

    ```bash
    module load gcc/15.2.0 cuda/13.0.2
    module load scalasca
    ```

### Instrumentation

=== "Roihu-CPU"

    Scalasca uses
    [the Score-P measurement infrastructure](https://perftools.pages.jsc.fz-juelich.de/cicd/scorep/tags/scorep-10.1/html/)
    for instrumentation of the target application. Score-P can be used
    also as a stand-alone tool without Scalasca.

    In order to instrument an application, you need to recompile the
    application using the Score-P instrumentation command `scorep`, which is added
    as a prefix to the original compile and link commands:

    ```bash
    module load scorep
    scorep mpicc -o my_prog my_prog.c
    ```

    or setting in a Makefile for C/C++ codes:

    ```bash
    CC=scorep mpicc
    ```

    or, similarly, for Fortran codes:

    ```bash
    F90=scorep mpif90
    ```

=== "Roihu-GPU"

    To instrument a CUDA application using MPI, enable CUDA instrumentation
    with `--cuda`:

    ```bash
    scorep --cuda --mpp=mpi nvcc -arch=sm_90 -ccbin mpicxx -o my_app my_app.cu
    ```

    For applications that do not use CUDA, follow the Roihu-CPU instrumentation
    instructions using the Roihu-GPU module environment.

    !!! note "GPU trace analysis is not supported in Scalasca"
        Scalasca 2.6.2 cannot analyze event traces containing GPU locations and
        may report `Locations of non-CPU type not yet supported`. You can still
        collect CUDA profiles using Score-P or analyze host-side traces with
        CUDA measurement disabled (see below).

### Measurement collection and analysis

While applications instrumented by Score-P can be executed directly
with a measurement configuration defined via environment variables,
the `scan` convenience command (short for `scalasca -analyze`) provided
by Scalasca can be used to control certain aspects of the Score-P
measurement environment during the execution of the target
application. To produce a performance measurement using an
instrumented executable, prefix `srun`
with the `scan` command in the batch job script:

```bash
...
#SBATCH --ntasks=32

module load scalasca
scan srun ./my_app
```

For hybrid MPI+OpenMP runs, set the number of threads as usual:
```bash
...
#SBATCH --ntasks=8
#SBATCH --cpus-per-task=4

module load scalasca

export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
scan srun ./my_app
```

When profiling a CUDA program, include the `SCOREP_CUDA_ENABLE` environment
variable:

```bash
...
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --gres=gpu:gh200:1

module load gcc/15.2.0 cuda/13.0.2
module load scalasca

export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
export SCOREP_CUDA_ENABLE=yes
scan srun ./my_app
```

By default, a flat profile is collected. Upon completion, measurement
results are stored in the experiment directory, which by default is
composed of the prefix `scorep_`, the target application executable
name, the run configuration (e.g., number of MPI ranks and OpenMP
threads), and the type of measurement, for example `scorep_my_app_1p2x4_sum`
for a profile of a run with 2 MPI tasks and 4 OpenMP threads per task.

!!! info "Experiment directories"
    * Scalasca does not overwrite an existing experiment directory.
    Remove or rename the old directory, or give each run its own name
    with `-e`, for example `scan -e run1 srun ./my_app`.
    * Do not set `SCOREP_EXPERIMENT_DIRECTORY` when using `scan`.
    Scalasca manages the experiment directory itself.

One can also collect event trace data. As tracing can produce huge
amounts of data, it is recommended to first estimate the size of
trace, and possibly filter out some functions from the measurement.
Estimate can be obtained with `scorep-score` command:

```text
$ scorep-score -r scorep_my_app_32_sum/profile.cubex

Estimated aggregate size of event trace:                   1022kB
Estimated requirements for largest trace buffer (max_buf): 129kB
Estimated memory requirements (SCOREP_TOTAL_MEMORY):       4097kB
(hint: When tracing set SCOREP_TOTAL_MEMORY=4097kB to avoid intermediate flushes
 or reduce requirements using USR regions filters.)

flt     type max_buf[B] visits time[s] time[%] time/visit[us]  region
         ALL    131,431 20,196   12.81   100.0         634.28  ALL
         MPI     95,054  8,076    8.65    67.5        1071.04  MPI
         USR     24,168  8,056    3.38    26.3         418.96  USR
         COM     12,168  4,056    0.78     6.1         193.47  COM
      SCOREP         41      8    0.00     0.0          48.00  SCOREP

         MPI     94,000  8,000    0.17     1.3          20.97  MPI_Sendrecv
         USR     12,000  4,000    0.00     0.0           0.25  swap_fields
         COM     12,000  4,000    0.00     0.0           0.53  exchange
         USR     12,000  4,000    3.33    26.0         832.89  evolve
         MPI        826     14    0.01     0.1         823.21  MPI_Recv
...
```

In order to filter out the measurement of `swap_fields` and `evolve`,
one can create a file `scorep.filter` with the contents:

```text
SCOREP_REGION_NAMES_BEGIN
 EXCLUDE
   swap_fields
   evolve
SCOREP_REGION_NAMES_END
```

and check the effect of filtering with `-f` option:

```bash
$ scorep-score -f scorep.filter -r scorep_my_app_32_sum/profile.cubex

Estimated aggregate size of event trace:                   835kB
Estimated requirements for largest trace buffer (max_buf): 105kB
...
```

One could now proceed with the trace collection by setting
`SCOREP_FILTERING_FILE` environment variable and by passing options
`-q` and `-t` to `scan` command:

```bash
...
#SBATCH --ntasks=32

module load scalasca

export SCOREP_FILTERING_FILE=scorep.filter

scan -q -t srun ./my_app
```

After the trace collection is finished, Scalasca will carry out
trace-analysis for identifying various performance bottlenecks,
such as time spent waiting in MPI barriers or for late senders.
With tracing enabled, the experiment directory would be
`scorep_my_app_32_trace`.

## Hardware counters

Score-P can record hardware counters through PAPI during the measurement,
for example the number of executed instructions:

```bash
export SCOREP_METRIC_PAPI=PAPI_TOT_INS
scan srun ./my_app
```

Counters for your own processes (user space) are available.
Run `papi_avail` on a compute node to list the counters that can be used.

## Analysis report examination

A text summary of an experiment can be produced on Roihu with:

```bash
scalasca -examine -s scorep_my_app_32_trace
```

This writes the summary to `scorep_my_app_32_trace/scorep.score`.
Individual metrics can be inspected with the Cube command-line tools,
for example the time spent waiting in MPI barriers:

```bash
cube_dump -m mpi_barrier_wait scorep_my_app_32_trace/scout.cubex
```

The graphical analysis report explorer (`square` / Cube GUI) is not available on Roihu.
You may install Scalasca or Cube on your local workstation, and copy the experiment
directory there for analysis, e.g. on your local workstation:

```bash
rsync -r username@roihu-cpu.csc.fi:/scratch/.../rundir/scorep_my_app_32_trace .
square scorep_my_app_32_trace
```

For large traces, one may copy only the post-processed trace analysis result
file `scorep_my_app_32_trace/scout.cubex`.

## More information

- [Scalasca user guide](https://apps.fz-juelich.de/scalasca/releases/scalasca/2.6/docs/manual/index.html)
- [Score-P user guide](https://perftools.pages.jsc.fz-juelich.de/cicd/scorep/tags/scorep-10.1/html/)
- [POP Online training](https://pop-coe.eu/further-information/online-training)
