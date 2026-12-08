# Moving data between your own CSC projects

CSC computing projects don’t provide possibility to archive data. Projects can have data on disks of CSC supercomputers, 
virtual machines in cPouta, in Pukki database service and in the Allas and Lumi-O object storage services. 
CSC projects can continue several years during which they can accumulate plenty of data, but when the project ends 
the data will be deleted after a sort grace period.  

The data, that needs to be preserved, must be copied to another location before the project is closed. 
Processed  ścientifc data can be copied to public science specific public repositories or to general research repositories like IDA.
If you continue to work with your data in another CSC project, consider first, what parts of your data really needs to moved to a new project. 
Copying everything from an old project to a new project is in most cases not reasonable.

In this document we discuss about copying data form one CSC project to another in CSC HPC and Object storage environments.  
In the examples below we assume that we have two CSC projects: `project_2000111` that will be closed soon, and a new `project_2000222` 
into which we want to move some data from the other project. 


##  Moving Allas data from project to another

At CSC, using [rclone](../../data/Allas/using_allas/rclone.md) in the Roihu login nodes provides the most efficient way to move data from
one Allas storage area to another. What may complicate the transfer process is that earlier the default Allas protocol was OpenStack Swift 
while now the default protocol is S3.  Thus the original data may have been stored in two alternative ways and the details of copying process 
depends on the case.  You can try to check the upload protocol by listing the buckets of the project. 
Bucket names that ends with extension `_segments`, indicate that data has been stored using Swift protocol.

*Note that the instructions below can’t be used for data that has been uploaded to Allas using SD Connect tools that are intended for sensitive data.*

### Case 1. Moving data that has been stored using Swift protocol

Login to Roihu and open Allas connection for both projects:

```txt
module load allas
allas-conf  --swift project_2000111
allas-conf project_2000222 
```
After this you have defined following rclone connections (referred as “remotes” in rclone documentation):

   * *allas:*   provides a Swift based Allas connection for project_2000111. This connection is valid for 8 hours.
   *  *s3allas:* and *s3allas-project_2000222:* provide S3 based permanent Allas connection for project_2000222.

We could now copy bucket `2000111-input-data` from  project_2000111 into a new bucket `2000111-input-data-copy` in project_2000222 with command:
```txt
rclone copy --transfers 16 -P allas:2000111-input-data s3allas:2000111-input-data-copy
```
Note that in the command above that the destination bucket can’t have the same name as the original bucket, as the bucket names 
must be unique through the whole Allas environment.

Also you should *not* copy from the old project the buckets that have extension `_segments` as the copying the main bucket 
( i.e. the corresponding bucket that does not have the  _segments extension) will include also the data from the segments bucket. 


### Case 2. Moving data uploaded with S3 protocol

In the case where the bucket list of the old project does not include `_segments` buckets, you can use following procedure:

Login to Roihu and open Allas connection for both projects:

```txt
module load allas
allas-conf project_2000111
allas-conf project_2000222 
```
After this you have defined following rcolne connections (referred as “remotes” in rclone documentation):
   
   * *s3allas-project_2000111:* provides a permanent S3 based Allas connection for project_2000111.
   * *s3allas:* and *s3allas-project_2000222:* provide S3 based permanent Allas connection for project_2000222

We could now copy bucket `2000111-input-data` from  project_2000111 into a new bucket `2000111-input-data-copy` in project:2000222 with command:

```txt
rclone copy --transfers 16 P s3allas-project_2000111:2000111-input-data s3allas-project_2000222:2000111-input-data-copy
```
  
Note that in the command above that the destination bucket can’t have the same name as the original bucket, 
as the bucket names  must be unique through the whole Allas environment.


## Moving data in Roihu from one project to another


Users that are members in several projects can use normal linux commands like `cp` and `mv` to move data between the `/scratch` and `/projappl` directories 
of different projects. For example:

```txt
cd scratch/project_2000111
mv job_33  scratch/project_2000222/
```

or 

```txt
cd scratch/project_2000111
cp -r  job_33  scratch/project_2000222/
```

The difference between the two examples above is that in the first command, directory `job_33` is moved from 
directory `/scratch/project_2000111` to `/scratch/project_2000222`. 
This makes the process very fast but it also means that after the command the moved directory (job_33) exists only in the new location.
`In the second example, `cp` command is used to make a copy of the job_33 directory to the new location.

However if the data needs to be preserved for later use only then it could be more useful to copy the 
data from e.g. the Roihu scratch area of the old project to the Allas area of the new  project. For example
```txt
cd /scratch/project_2000111
module load allas
allas-conf  project_2000222
```
*Upload option 1.* Directory job_33 is stored to Allas as one tar-file in the bucket data-from-2000111 owned by project_2000222
```txt
a-put  job_33  -b  data-from-2000111
```
*Upload option 2.*  Files form job_33 stored as separate objects to bucket data-from-2000111 owned by project_2000222
```txt
rclone copy -P -transfers 16 job_33  s3allas:data-from-2000111 
```
*Upload option 3.* Files from job_33 are stored to the [allas-backup](../../data/Allas/using_allas/allas-backup.md)
repository of project_2000222
```txt
allas-backup  job_33 
``
