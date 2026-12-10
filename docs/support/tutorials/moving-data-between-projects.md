# Moving data between your own CSC projects

CSC computing projects are not meant for archiving data. Projects can have data on the disks of CSC supercomputers,
in virtual machines in cPouta, in the Pukki database service, and in the Allas and LUMI-O object storage services.
CSC projects can continue for several years, during which they can accumulate plenty of data, but when the project ends,
the data will be deleted after a short grace period.

Data that needs to be preserved must be copied to another location before the project is closed.
Processed scientific data can be copied to discipline-specific public repositories or to general research repositories like IDA.
If you continue to work with your data in another CSC project, first consider which parts of your data really need to be moved to the new project.
In most cases, copying everything from an old project to a new project is not reasonable.

This tutorial discusses copying data from one CSC project to another in the CSC supercomputing (Roihu) and Allas object storage environments.
Data in cPouta virtual machines, Pukki databases and LUMI-O is not covered here.
In the examples below, we assume that we have two CSC projects: `project_2000111`, which will be closed soon, and a new `project_2000222`,
into which we want to move some data from the old project.

## Moving Allas data from one project to another

At CSC, using [rclone](../../data/Allas/using_allas/rclone.md) on the Roihu login nodes provides the most efficient way to move data from
one Allas storage area to another. What may complicate the transfer process is that earlier the default Allas protocol was OpenStack Swift,
while now the default protocol is S3. Thus, the original data may have been stored in two alternative ways, and the details of the copying process
depend on the case. You can check this by listing the buckets of the old project.
Swift-based uploads store files larger than 5 GB in separate buckets whose names end with `_segments`.
If you see `_segments` buckets, use the Swift-based procedure in Case 1. Otherwise, the S3-based procedure in Case 2 works.

!!! note
    The instructions below can't be used for data that has been uploaded to Allas using the SD Connect tools that are intended for sensitive data.

### Case 1. Moving data that has been stored using the Swift protocol

Log in to Roihu and open an Allas connection for both projects:

```bash
module load allas
allas-conf --swift project_2000111
allas-conf project_2000222
```

After this, you have the following rclone connections (referred to as "remotes" in the rclone documentation):

* `allas:` provides a Swift-based Allas connection to `project_2000111`. This connection is valid for 8 hours.
* `s3allas:` and `s3allas-project_2000222:` provide a permanent S3-based Allas connection to `project_2000222`.

You can now copy bucket `2000111-input-data` from `project_2000111` into a new bucket `2000111-input-data-copy` in `project_2000222` with the command:

```bash
rclone copy --transfers 16 -P allas:2000111-input-data s3allas:2000111-input-data-copy
```

Note that the destination bucket can't have the same name as the original bucket, as bucket names
must be unique across the whole Allas environment.

Also, you should *not* copy the buckets that have the extension `_segments` from the old project, as copying the main bucket
(i.e. the corresponding bucket that does not have the `_segments` extension) also includes the data from the segments bucket.

### Case 2. Moving data uploaded with the S3 protocol

If the bucket list of the old project does not include `_segments` buckets, you can use the following procedure.

Log in to Roihu and open an Allas connection for both projects:

```bash
module load allas
allas-conf project_2000111
allas-conf project_2000222
```

After this, you have the following rclone connections (referred to as "remotes" in the rclone documentation):

* `s3allas-project_2000111:` provides a permanent S3-based Allas connection to `project_2000111`.
* `s3allas:` and `s3allas-project_2000222:` provide a permanent S3-based Allas connection to `project_2000222`.

You can now copy bucket `2000111-input-data` from `project_2000111` into a new bucket `2000111-input-data-copy` in `project_2000222` with the command:

```bash
rclone copy --transfers 16 -P s3allas-project_2000111:2000111-input-data s3allas-project_2000222:2000111-input-data-copy
```

Note that the destination bucket can't have the same name as the original bucket, as bucket names
must be unique across the whole Allas environment.

## Moving data in Roihu from one project to another

Users who are members of several projects can use normal Linux commands like `cp` and `mv` to move data between the `/scratch` and `/projappl` directories
of different projects. For example:

```bash
cd /scratch/project_2000111
mv job_33 /scratch/project_2000222/
```

or

```bash
cd /scratch/project_2000111
cp -r job_33 /scratch/project_2000222/
```

The difference between the two examples above is that in the first one, directory `job_33` is moved from
directory `/scratch/project_2000111` to `/scratch/project_2000222`.
This makes the process very fast, but it also means that after the command, the moved directory (`job_33`) exists only in the new location.
In the second example, the `cp` command is used to make a copy of the `job_33` directory in the new location.

However, if the data only needs to be preserved for later use, it could be more useful to copy the
data from, e.g., the Roihu scratch area of the old project to the Allas area of the new project. For example:

```bash
cd /scratch/project_2000111
module load allas
allas-conf project_2000222
```

*Upload option 1.* Directory `job_33` is stored in Allas as one tar file in bucket `data-from-2000111` owned by `project_2000222`:

```bash
a-put job_33 -b data-from-2000111
```

*Upload option 2.* Files from `job_33` are stored as separate objects in bucket `data-from-2000111` owned by `project_2000222`:

```bash
rclone copy -P --transfers 16 job_33 s3allas:data-from-2000111
```

*Upload option 3.* Files from `job_33` are stored in the [allas-backup](../../data/Allas/using_allas/a_backup.md)
repository of `project_2000222`:

```bash
allas-backup job_33
```
