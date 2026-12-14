---
tags:
  - Free
catalog:
  name: Extrae
  description: Tracing tool for parallel programs, produces Paraver traces
  disciplines:
    - Miscellaneous
  license_type: Free
  unchecked: true
  available_on:
    - Roihu
---

# Extrae

[Extrae](https://tools.bsc.es/extrae) is an open-source tracing tool developed
at the Barcelona Supercomputing Center (BSC). It records a timeline of
computation, MPI calls, OpenMP parallel regions, hardware performance counters
and source code references for the MPI processes and OpenMP/POSIX threads
in your program.
The result is a trace that can be explored with
[Paraver](https://tools.bsc.es/paraver) and replayed with
[Dimemas](./dimemas.md) to predict how the program would behave on a
different network.

Extrae supports applications written in C, C++ and Fortran that use MPI,
OpenMP, POSIX threads or a combination of these. In most cases the
application does not need to be recompiled, as Extrae is loaded into the
program at runtime.

For profiles and automatic analysis of MPI communication and
synchronization bottlenecks, see also [Scalasca](./scalasca.md) and
[TAU](./tau.md).

## Available

* Roihu-CPU: 5.1.10

Extrae is built with support for MPI, OpenMP, POSIX threads, PAPI hardware
performance counters and call-stack unwinding. Dynamic instrumentation with
Dyninst and CUDA tracing are not included.

## License

Extrae is distributed under the GNU Lesser General Public License (LGPL) 2.1.
Usage is possible for both academic and commercial purposes.

## Usage

Using Extrae involves four steps:

1. Configuring what to trace in an XML file
2. Running the application with an Extrae tracing library
3. Merging the intermediate files into a Paraver trace
4. Analysing the trace

Tracing records every event, so traces can quickly grow very large based on the
number of processes and the run time. Start with a short, representative run
with few processes before tracing larger jobs.

### Loading the module

Extrae is built with GCC and OpenMPI, which are loaded by default on Roihu-CPU.
Load Extrae with:

```bash
module load extrae
```

If you have changed the default module environment, load the appropriate
compiler and MPI modules first:

```bash
module load gcc/15.2.0 openmpi/5.0.10
module load extrae
```

### Configuration file

Extrae reads its settings from an XML file given in the environment variable
`EXTRAE_CONFIG_FILE`. Copy one of the example files shipped with Extrae
as a starting point:

```bash
cp $EXTRAE_HOME/share/example/MPI/extrae.xml .
```

Examples for other programming models, such as `MPI+OMP`, `OMP` and
`PTHREAD`, are in the neighbouring directories under
`$EXTRAE_HOME/share/example/`. The file `extrae_explained.xml` in the `MPI`
directory describes every option.

The example files define hardware counter sets for Intel processors with up
to eight counters. Roihu-CPU nodes have AMD processors, on which PAPI
provides six hardware counters. Replace the `<counters>` section with
counters that are available, for example:

```xml
<counters enabled="yes">
  <cpu enabled="yes" starting-set-distribution="1">
    <set enabled="yes" domain="all" changeat-time="0s">
      PAPI_TOT_INS,PAPI_TOT_CYC,PAPI_BR_INS,PAPI_BR_MSP,PAPI_L1_DCM
    </set>
  </cpu>
  <network enabled="no" />
  <resource-usage enabled="no" />
  <memory-usage enabled="no" />
</counters>
```

The `<merge>` section controls whether the trace is merged automatically at
the end of the run. To merge separately (see below), set
`<merge enabled="no" ...>`.

For instructions on finding the available PAPI counters on Roihu-CPU,
see the section [Hardware counters](#hardware-counters) below.

### Tracing libraries

Choose the tracing library that matches the programming model and the
language of the application. C/C++ and Fortran MPI programs use different
libraries:

| Application  | C/C++                | Fortran               |
|--------------|----------------------|-----------------------|
| MPI          | `libmpitrace.so`     | `libmpitracef.so`     |
| MPI+OpenMP   | `libompitrace.so`    | `libompitracef.so`    |
| MPI+pthreads | `libptmpitrace.so`   | `libptmpitracef.so`   |
| OpenMP       | `libomptrace.so`     | `libomptrace.so`      |
| pthreads     | `libpttrace.so`      | `libpttrace.so`       |
| Serial       | `libseqtrace.so`     | `libseqtrace.so`      |

The libraries are in `$EXTRAE_HOME/lib`.

To get function names and source lines in the trace, compile the
application with `-g` in addition to the usual optimisation flags.

### Running with tracing

Load the tracing library with `LD_PRELOAD` when the application starts.
Set `LD_PRELOAD` only for the application, not for `srun` itself, for
example by starting the program through `env`. To trace a hybrid
MPI+OpenMP application with 8 MPI tasks and 4 threads per task:

```bash
#SBATCH --ntasks=8
#SBATCH --cpus-per-task=4

module load extrae

export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
export EXTRAE_CONFIG_FILE=$PWD/extrae.xml

srun env LD_PRELOAD=$EXTRAE_HOME/lib/libompitrace.so ./my_app
```

For a pure MPI C application, use `libmpitrace.so` and leave out the
`OMP_NUM_THREADS` setting or set it to one.
For a Fortran application, use the library ending in `f`,
as shown in the table above.

During the run, Extrae writes intermediate files to the working directory:
`TRACE.mpits`, `TRACE.sym` and directories `set-0`, `set-1` and so on,
containing one `.mpit` file per process and thread.

### Merging the trace to create a Paraver trace file

Merge the intermediate files into a Paraver trace with `mpi2prv`:

```bash
mpi2prv -f TRACE.mpits -o my_app.prv
```

This produces three files that belong together: `my_app.prv` (the trace),
`my_app.pcf` (names of events and states) and `my_app.row` (names of
processes and threads).

For large traces, use the parallel merger `mpimpi2prv` in a batch job,
for example with the same number of tasks as the traced run:

```bash
srun mpimpi2prv -f TRACE.mpits -o my_app.prv
```

### User events and tracing parts of a run

The Extrae API lets the application mark its own phases in the trace, for
example the iterations of a main loop. Include `extrae_user_events.h` and emit
events with a type and value of your choice:

```c
#include "extrae_user_events.h"

for (int it = 1; it <= niters; it++) {
    Extrae_event(1000, it);   /* type 1000, value = iteration */
    compute();
    exchange();
    Extrae_event(1000, 0);    /* value 0 ends the event */
}
```

`Extrae_shutdown()` and `Extrae_restart()` stop and resume tracing, which
helps to limit the trace to the interesting part of a long run.

Programs that call the API are linked with the tracing library instead of
using `LD_PRELOAD`:

```bash
mpicc -g -O2 -fopenmp -I$EXTRAE_HOME/include my_app.c \
      -L$EXTRAE_HOME/lib -Wl,-rpath,$EXTRAE_HOME/lib -lompitrace -o my_app
```

Run the program with `srun ./my_app` and `EXTRAE_CONFIG_FILE` set.

## Hardware counters

Extrae records hardware counters through PAPI at every traced event. Counters
for your own processes (user space) are available. Run `papi_avail` on a
compute node to list the counters that can be used.

The `papi_best_set` tool in `$EXTRAE_HOME/bin` helps to group the counters you
want into sets that the processor can measure at the same time.

## Analysis of the trace

Traces are analysed with [Paraver](https://tools.bsc.es/paraver). Paraver
shows timelines of MPI calls, computation phases, messages and counter
values per process and thread, and computes profiles and histograms from
them. Its *Hints* menu offers ready-made views for traces produced by
Extrae.

<!-- TODO: link to the Paraver page when the Paraver module is added to Roihu -->

To use Paraver on your workstation, download it from the
[BSC tools download page](https://tools.bsc.es/downloads) and copy the
trace files there. Copy all three files, for example:

```bash
rsync username@roihu-cpu.csc.fi:/scratch/.../rundir/my_app.{prv,pcf,row} .
wxparaver my_app.prv
```

To predict how the traced MPI run would behave with a different network,
replay the trace with [Dimemas](./dimemas.md).

## More information

- [Extrae home page](https://tools.bsc.es/extrae)
- [Extrae user guide](https://tools.bsc.es/doc/html/extrae/)
- [Extrae and Paraver hands-on (PDF)](https://git.tools.bsc.es/sites/default/files/documentation/slides/Extrae-Paraver-Hands-On.pdf)
- [POP Online training](https://pop-coe.eu/further-information/online-training)