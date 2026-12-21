# Preparing for service breaks

## Background

Interruptions to HPC system availability have become more frequent recently due
to urgent security updates. The rapid adoption of AI for discovering
vulnerabilities across system software and applications has significantly
increased the rate at which critical patches are released. Applying these
patches cannot be delayed. A root-privilege breach could compromise the
confidentiality, integrity, and availability of all user data, potentially
leading to unauthorized data leaks or complete system loss. This guide outlines
best practices to minimize the impact of these unscheduled interruptions on your
research.

## Local development and data management

Developing and testing your code locally on smaller test datasets is an
effective way to minimize disruptions:

* **Faster development cycles**: Local testing reduces your reliance on remote HPC
  availability and speeds up debugging.

* **Improved portability**: Writing code that runs on both your local workstation
  and the HPC cluster naturally enforces better software design and portability.

* **Version control**: Treat all critical files, including workflow scripts,
  visualization code, and manuscripts, as source code. Use a version control
  platform like GitHub to track changes and maintain off-site backups.

* **Data redundancy**: Always store important research data in at least two separate
  locations. Never rely on scratch directories for long-term storage or backups.

## Batch jobs, requeueing, and internet connectivity

### Handling job requeueing

If a compute node fails or a system error occurs, the Slurm workload manager
automatically resubmits affected batch jobs to the queue by default.

* **Billing**: Jobs that failed due to system errors and were automatically requeued
  do not consume billing units.

* **Checkpointing**: Whenever possible, design and test your batch scripts to be
  fault-tolerant (e.g., by implementing checkpointing) so they can cleanly
  resume upon resubmission. Otherwise, a requeued job will start from the
  beginning, and a script that can't safely run twice may e.g. overwrite or
  duplicate its results or output files.

* **Dependencies**: Requeued jobs retain their original Job ID, meaning job
  dependency chains will generally recover automatically, though edge cases may
  occur.

If you do not want Slurm to automatically resubmit a specific job, add the
following directive to your batch script:

```bash
#SBATCH --no-requeue
```

You can review your job history, including requeued jobs, using the `sacct` command.
For example, to list all of your jobs from the past four weeks:

```bash
sacct -X -D -u $USER -S now-4weeks
```

### Managing internet access

During urgent security mitigations, external network access from compute nodes
may be disabled alongside login access. Batch jobs attempting to reach the
internet during these windows may fail or hang indefinitely.

* Design batch jobs to run completely offline whenever possible (e.g., by
  pre-downloading datasets and dependencies on login nodes beforehand).

* If external connections are unavoidable, implement strict connection timeouts
  and error recovery in your scripts.


## Data transfers during service breaks

Use [sftp.roihu.csc.fi](https://docs.csc.fi/data/moving/fallback/) for
data transfers from Roihu to a local machine. This read-only service
can often be kept open during service breaks, even when connections to
the regular login nodes are disabled.


## Maintenance and system status

HPC maintenance is typically performed during standard office hours.
Scheduled service breaks are announced well in advance by email and in
[research.csc.fi](https://research.csc.fi/service-break/).
Urgent unscheduled service breaks are notified to users via email as early
as possible.

If no service break has been announced, and you suddenly lose access
to the login nodes, external connections have likely been temporarily
restricted to mitigate an active security vulnerability.

Once login nodes are accessible again, you can check cluster availability using
the `sinfo` command:

* **View partition overview**: See which nodes are assigned to each partition (note
  that nodes may be shared across multiple partitions):

    ```bash
    sinfo -s
    ```

* **Check specific partitions**: View the status of individual nodes within a
  specific partition:

    ```bash
    sinfo -p <partition_name>
    ```

* **Identify unavailable nodes**: List nodes that are currently offline along with
  the reason for their unavailability:

    ```bash
    sinfo -R
    ```
