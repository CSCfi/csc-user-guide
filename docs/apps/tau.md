---
tags:
  - Free
catalog:
  name: TAU
  description: Performance analysis toolkit for parallel programs
  disciplines:
    - Miscellaneous
  license_type: Free
  unchecked: true
  available_on:
    - Roihu
---

# TAU

[TAU](https://www.cs.uoregon.edu/research/tau/home.php) (Tuning and Analysis
Utilities) is an open-source toolkit for performance analysis of parallel
programs. It measures where an application spends its time, broken down by
function, MPI process and thread, and can also record hardware counters.
TAU supports applications written in C, C++ and Fortran that use MPI,
OpenMP, or MPI+OpenMP parallelization. On Roihu-GPU, TAU also supports
analysing CUDA applications.

For automatic analysis of MPI communication and synchronization bottlenecks,
see also [Scalasca](./scalasca.md).

## Available

* Roihu-CPU: 2.36
* Roihu-GPU: 2.36

On both systems, TAU is built with support for MPI, OpenMP, PAPI hardware
performance counters and PDT (Program Database Toolkit) source instrumentation.
On Roihu-GPU, TAU additionally supports CUPTI (CUDA Profiling Tools Interface)
for measuring CUDA kernels and API calls.

## License

Usage is possible for both academic and commercial purposes.

## Usage

Using TAU involves three steps:

1. Instrumentation
2. Execution and measurement
3. Analysis of the results

Instrumentation adds overhead and may affect application runtime. Start with a
short, representative run before measuring larger or longer-running jobs.

### Loading the module

=== "Roihu-CPU"

    TAU is built with GCC and Open MPI, which are loaded by default. Load TAU
    with:

    ```bash
    module load tau
    ```

    If you have changed the default module environment, load the appropriate
    compiler and MPI modules first:

    ```bash
    module load gcc/15.2.0 openmpi/5.0.10
    module load tau
    ```

=== "Roihu-GPU"

    TAU is built with GCC 15.2.0 and CUDA 13.0.2. Load TAU with:

    ```bash
    module load gcc/15.2.0 cuda/13.0.2
    module load tau
    ```

    Make sure that a compatible Open MPI module is also loaded for MPI
    applications.

### Instrumentation

=== "Roihu-CPU"

    To instrument an application, recompile it with the TAU compiler wrappers
    instead of the usual compilers. The wrappers call the MPI compilers
    themselves, so they replace `mpicc`, `mpicxx` and `mpif90`:

    | Language | Instead of | Use        |
    |----------|------------|------------|
    | C        | `mpicc`    | `tau_cc.sh`  |
    | C++      | `mpicxx`   | `tau_cxx.sh` |
    | Fortran  | `mpif90`   | `tau_f90.sh` |

    For example:

    ```bash
    tau_cc.sh -O2 -fopenmp -o my_app my_app.c
    ```

    or in a Makefile for C/C++ codes:

    ```bash
    CC=tau_cc.sh
    CXX=tau_cxx.sh
    ```

    or, similarly, for Fortran codes:

    ```bash
    F90=tau_f90.sh
    ```

    Use the wrappers for both compilation and linking. When rebuilding an
    existing application, perform a clean build.

    By default, TAU instruments the source code using its PDT parser, which adds
    timers to every function. MPI calls and OpenMP threads are measured
    automatically.

    The PDT parser supports C up to the C99 standard. For C code that uses
    newer language features, or if source instrumentation otherwise fails, use
    compiler-based instrumentation instead:

    ```bash
    export TAU_OPTIONS="$TAU_OPTIONS -optCompInst"
    ```

=== "Roihu-GPU"

    For CUDA applications, TAU can collect performance data at runtime through
    CUPTI without using the TAU compiler wrappers. Compile the application as
    usual, for example:

    ```bash
    nvcc -arch=sm_90 -ccbin mpicxx -o my_app my_app.cu
    ```

    CUDA measurements are enabled at runtime using `tau_exec` (see below).
    This approach measures CUDA activities and supported library calls, but does
    not automatically instrument every user-defined CPU function.

    For applications that do not use CUDA, follow the Roihu-CPU instrumentation
    instructions using the Roihu-GPU module environment.

### Execution and measurement

TAU writes profile files to the working directory by default. Set `PROFILEDIR`
to store the results in a separate directory. Using the Slurm job ID in the
name prevents profiles from different jobs from being mixed.

=== "Roihu-CPU"

    Run the instrumented application normally with `srun`. For example, to
    measure a hybrid MPI+OpenMP application with 8 MPI tasks and 4 threads per
    task:

    ```bash
    #SBATCH --ntasks=8
    #SBATCH --cpus-per-task=4

    module load tau

    export OMP_NUM_THREADS=$SLURM_CPUS_PER_TASK
    export PROFILEDIR="$PWD/tau_profiles_${SLURM_JOB_ID}"
    mkdir -p "$PROFILEDIR"

    srun ./my_app
    ```

    For a pure MPI application, adjust the resource requests and omit the
    `OMP_NUM_THREADS` setting.

=== "Roihu-GPU"

    For CUDA applications, run the application through `tau_exec`:

    ```bash
    #SBATCH --ntasks=1
    #SBATCH --cpus-per-task=1
    #SBATCH --gres=gpu:gh200:1

    module load gcc/15.2.0 cuda/13.0.2
    module load tau

    export PROFILEDIR="$PWD/tau_profiles_${SLURM_JOB_ID}"
    mkdir -p "$PROFILEDIR"

    srun tau_exec -T papi,mpi,cupti,pdt,openmp -cupti ./my_app
    ```

    Request GPU resources as usual in the batch script. The `-T` option selects
    the TAU configuration and `-cupti` enables CUDA performance measurements.

    For CPU-only applications instrumented with the TAU compiler wrappers, run
    the executable directly with `srun`, as in the Roihu-CPU example.

For a typical CPU time profile, TAU writes one file per measured MPI process
and thread, named `profile.<rank>.0.<thread>`. The hybrid example above would
normally produce 32 files if all threads are used. CUDA measurements can add
profiling locations, and measurements of multiple metrics use separate
subdirectories.

### Hardware performance counters

TAU can record CPU hardware performance counters through PAPI (Performance
Application Programming Interface). For example, to measure time and the
number of instructions executed, add the following to the batch script before
running the application:

```bash
export TAU_METRICS=TIME:PAPI_TOT_INS
```

Run the application as in the previous section. When multiple metrics are
recorded, TAU stores the profiles in separate `MULTI__*` subdirectories, such
as `MULTI__TIME` and `MULTI__PAPI_TOT_INS`.

The availability of different counters depends on the processor architecture and system
configuration. Run `papi_avail` on a compute node to list the available PAPI
counters.

## Analysis of the results

In the following examples, replace `123456` with the Slurm job ID of the
measurement.

### Command-line analysis with pprof

Use `pprof` on Roihu to view a text summary of the profiles. Run it in the
directory containing the profile files:

```bash
cd tau_profiles_123456
pprof -s          # Summary over all processes and threads
pprof             # Individual profiles and summary information
```

The summary lists exclusive and inclusive time, the number of calls and the
average time per call for each function.

* Exclusive time is the time spent in the function itself, excluding time in
  functions called by it.
* Inclusive time also includes time spent in called functions.

Total times aggregated over MPI processes and threads are not the elapsed
wall-clock time of the application. CUDA kernel timings can also overlap with
CPU activity and other GPU activity.

For larger applications, sort the summary by exclusive time or limit the
number of displayed functions:

```bash
pprof -s -m
pprof -s -n 20
```

If multiple metrics were recorded, run `pprof` in the subdirectory of the
metric you want to examine, for example `MULTI__TIME`.

### Graphical analysis with ParaProf

ParaProf is TAU's graphical profile analysis tool. To examine results on your
workstation, first pack the profiles into a single file on Roihu:

```bash
cd tau_profiles_123456
paraprof --pack my_app.ppk
```

For multiple metrics, run the packing command from the directory containing the
`MULTI__*` subdirectories to include all metrics.

Copy the packed profile to your workstation. Run the following commands on
your workstation, replacing the example path with the actual location of the
file:

```bash
rsync username@roihu-cpu.csc.fi:/scratch/.../rundir/tau_profiles_123456/my_app.ppk .
```

Open the profile using a local TAU installation:

```bash
paraprof my_app.ppk
```

## More information

- [TAU home page](https://www.cs.uoregon.edu/research/tau/home.php)
- [TAU user guide](https://www.cs.uoregon.edu/research/tau/docs/newguide/)
- [POP Online training](https://pop-coe.eu/further-information/online-training)
