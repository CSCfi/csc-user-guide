---
tags:
  - Free
catalog:
  name: ORCA
  description: General-purpose quantum chemistry package
  license_type: Free
  disciplines:
    - Chemistry
  available_on:
    - Roihu
---

# ORCA

[ORCA](https://orcaforum.kofo.mpg.de/) is an ab initio quantum chemistry
program package that contains modern electronic structure methods including density functional
theory, many-body perturbation, coupled cluster, multireference methods, and semi-empirical
quantum chemistry methods. Its main field of application is larger molecules, transition metal
complexes, and their spectroscopic properties. ORCA is developed in the research group of
[Frank Neese](https://en.wikipedia.org/wiki/Frank_Neese). The free version is available only
for academic use at academic institutions.

## Available

- Roihu-CPU: 6.1.1, 7.0.0

Due to licensing, every user has to install their own copy of the program.

## License

ORCA users should register, agree to the EULA, download and install a private copy of the
program (via [the ORCA forum website](https://orcaforum.kofo.mpg.de/)). The
free version is available only for academic use at academic institutions.

## Usage

Download the Linux x86-64 shared version of ORCA 7.0.0,
`orca_7_0_0_linux_x86-64_shared_openmpi418_avx2.tar.xz`, and upload it to `$TMPDIR`
(`/tmp/<username>`) on a Roihu-CPU login node. The installation needs about 4 GiB, and
the default `/projappl` quota is 15 GiB, so a second ORCA version or other software may
need more. Unpacking from `$TMPDIR` keeps the 0.5 GiB archive out of your quota.
`$TMPDIR` is local to each login node, so unpack on the same node you uploaded to.

Check that `/projappl` has room with `csc-workspaces`, then unpack and delete the archive:

```bash
mkdir -p /projappl/<project>/<user>/orca
tar xf $TMPDIR/orca_7_0_0_linux_x86-64_shared_openmpi418_avx2.tar.xz \
    -C /projappl/<project>/<user>/orca
rm $TMPDIR/orca_7_0_0_linux_x86-64_shared_openmpi418_avx2.tar.xz
```

If the quota is too small, [apply for more](../accounts/how-to-increase-disk-quotas.md)
in MyCSC.

ORCA 6.1.1 is installed the same way from
`orca_6_1_1_linux_x86-64_shared_openmpi418_avx2.tar.xz` and used with `module load orca/6.1.1`.

Set `ORCADIR` to your installation **before** loading the module. The module loads
`gcc/15.2.0` and `openmpi/5.0.10` for you, and ORCA starts its MPI processes itself, so no
`mpirun` or `srun` is needed. Single-node parallel runs have been tested with ORCA 7.0.0,
on both Lustre and SBF fast disk. A two-node run was also tested, on Lustre.

Submit jobs from the **CPU login node** (`roihu-cpu`).

### Example batch scripts

A basic parallel job on one node. For all partitions, see
[Roihu batch job partitions](../supercomputing/running/batch-job-partitions.md).

```bash
#!/bin/bash
#SBATCH --partition=small
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=12
#SBATCH --mem-per-cpu=3334        # MB, %maxcore / 0.8
#SBATCH --account=<project>
#SBATCH --time=01:00:00

export ORCADIR=/projappl/<project>/<user>/orca/orca_7_0_0_linux_x86-64_shared_openmpi418_avx2
module purge
module load orca/7.0.0

${ORCADIR}/orca orca.inp > orca.out
```

#### Fast disk (SBF)

Wave function-based correlation methods, both single and multireference, often
do a lot of disk I/O. Large DFT calculations, especially property calculations,
can also benefit. ORCA creates temporary files for each MPI process, so
running on fast [disaggregated NVMe storage](../supercomputing/disk.md#disaggregated-storage)
(SBF) is recommended for most parallel jobs. It speeds them up and keeps the
load off Lustre. The storage exists only during the job, so copy your results
back before the script ends.

```bash
#!/bin/bash
#SBATCH --partition=small
#SBATCH --nodes=1
#SBATCH --ntasks-per-node=12
#SBATCH --mem-per-cpu=3334        # MB, %maxcore / 0.8
#SBATCH --account=<project>
#SBATCH --time=01:00:00
#SBATCH --bb="#BB_LUA SBF storagesize=100GB path=/sbf/data"

export ORCADIR=/projappl/<project>/<user>/orca/orca_7_0_0_linux_x86-64_shared_openmpi418_avx2
module purge
module load orca/7.0.0

mountpoint -q /sbf/data || { echo "SBF not mounted"; exit 1; }
workdir=/sbf/data/$SLURM_JOB_ID
mkdir -p $workdir
cp orca.inp $workdir/            # also copy any files the input reads, e.g. .xyz
cd $workdir

${ORCADIR}/orca orca.inp > ${SLURM_SUBMIT_DIR}/orca.out
cp orca.gbw ${SLURM_SUBMIT_DIR}/  # copy back any other files you need
```

Set `storagesize` large enough for ORCA's scratch files. For a quick alternative, node-local
`$TMPDIR` gives 20 GiB on `small` and 600 GiB on `medium` without a separate reservation.

!!! note "Parallel processes and memory"
    Set `%pal nprocs` in your input to the total number of MPI tasks
    (`--nodes` × `--ntasks-per-node`). `%maxcore` sets the memory per process
    in MB, but ORCA can use more than this value. Set `%maxcore` to about 80%
    of `--mem-per-cpu`, for example `%maxcore 2667` and `--mem-per-cpu=3334`
    for 12 tasks and 40 GB in total.

    After a run, you can check the memory usage:

    ```bash
    sacct -j <jobid> --format=JobID,MaxRSS,Elapsed,State
    ```

    `MaxRSS` includes file cache, so it can be higher than the memory ORCA
    actually needs. If it is much lower than the reserved memory, try
    smaller `--mem-per-cpu` in small steps. With fewer processes, ORCA may
    need more memory per process, so increase `%maxcore` proportionally.

### Performance example

DLPNO-CCSD(T)/aug-cc-pVTZ single-point energy of naphthalene with TightPNO,
ORCA 7.0.0, files on Lustre. Each job had a full Roihu-CPU node reserved, with all its
memory available, so the `%maxcore` × tasks column is the ORCA setting, not the Slurm
reservation. The input file,
[naphthalene_dlpno.inp](https://a3s.fi/project_2001659-orca/naphthalene_dlpno.inp),
is for 12 tasks. Only `%pal nprocs` and `%maxcore` were changed for the other runs.

| MPI tasks | Run time (min) | `%maxcore` × tasks (GiB) | Peak memory used (GiB) | Peak disk use (GiB) |
|-----------|----------------|--------------------------|------------------------|---------------------|
| 6         | 61             | 47                       | 47                     | 33                  |
| 12        | 46             | 59                       | 53                     | 34                  |
| 24        | 37             | 117                      | 101                    | 34                  |
| 48        | 29             | 234                      | 201                    | 34                  |

`%maxcore` was 8000 MB for 6 tasks and 5000 MB for the others. Peak memory
excludes file cache. It stayed below `%maxcore` × tasks in all runs, but reached
99% of it with 6 tasks. Peak disk use hardly depends on the number of tasks.

Doubling the number of tasks shortens this job by only 20–25%, so check the
scaling before using many tasks.

On shared nodes, run times can vary considerably (we saw 48 to 62 min for the
same 12-task job), depending on other jobs on the node and on where the
processes are placed. For benchmarking, reserve a full node and repeat the runs.

## References

The generic references for ORCA are:

- Frank Neese. The ORCA program system. Wiley Interdiscip. Rev. Comput. Mol.
  Sci., 2(1):73–78, 2012. doi:<https://doi.wiley.com/10.1002/wcms.81>.
- Frank Neese. Software update: the ORCA program system, version 4.0. Wiley
  Interdiscip. Rev. Comput. Mol. Sci., 8(1):e1327, 2018.
  doi:<https://doi.wiley.com/10.1002/wcms.1327>.
- Frank Neese, Frank Wennmohs, Ute Becker, and Christoph Riplinger. The ORCA
  quantum chemistry program package. J. Chem. Phys., 152(22):224108, 2020.
  doi:<https://aip.scitation.org/doi/10.1063/5.0004608>.

Please do not only cite the above generic references, but also cite in addition
the [original papers](https://www.faccts.de/docs/orca/6.0/manual/contents/public.html)
that report the development and ORCA implementation of the methods you have
used in your studies!

## More information

- [ORCA Forum (login with the same credentials as you used for downloading)](https://orcaforum.kofo.mpg.de/)
- [ORCA 7 Manual](https://orca-manual.mpi-muelheim.mpg.de/)
- [ORCA 6 Changes](https://www.faccts.de/docs/orca/6.0/manual/contents/changes.html)
- [ORCA 6 Manual](https://www.faccts.de/docs/orca/6.0/manual/)
- [ORCA 6 Tutorials](https://www.faccts.de/docs/orca/6.0/tutorials/)
- [ORCA YouTube channel, including ORCA 7 tutorials](https://www.youtube.com/@orcaquantumchemistry)
- [ORCA Input Library, containing example inputs](https://sites.google.com/site/orcainputlibrary/home)
- [Tutorial: Using Avogadro2 with Gaussian and ORCA](../support/tutorials/avogadro2-gaussian-orca.md)
