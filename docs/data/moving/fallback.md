# Accessing files on Roihu during maintenance breaks

--8<-- "ssh-ca.md"

The SFTP server `sftp.roihu.csc.fi` is a fallback for getting your data out of
Roihu when the rest of the system is unavailable, for example during
maintenance breaks or outages of the login nodes.
The access is designed to be more resilient to published security vulnerabilities and give **read-only access** to users even when the rest of Roihu is inaccessible. There is however the small possibility that there are specific vulnerabilities targeting the network, ssh or sftp which would necessitate CSC to reboot the service or make it unavailable. 

You log in with your CSC username, SSH key and SSH certificate, in the same way
as you log in to the Roihu login nodes.

The SFTP server supports  **Read-only** access via the `sftp`, `scp` and `rclone` commands. Graphical tools like WinScp and FileZilla also work with just changing the hostname from `roihu-cpu.csc.fi` to `sftp.roihu.csc.fi` and otherwise following the [graphical file transfer instructions](graphical_transfer.md/index.html#graphical-file-transfer-tools)

**Note:** `rsync` will not work with `sftp.roihu.csc.fi`. 


## Using sftp interactively

!!! tip
    The `sftp` command accepts the same configuration and command line arguments as the `ssh` command for specifying where to find the keys, as explained in [Connecting instructions](/supercomputing/connecting/ssh-unix.md/#ssh-key-or-certificate-file-with-non-default-name-or-location).

Open an SFTP session from your local computer with:

```bash
sftp <username>@sftp.roihu.csc.fi
```

You will get an `sftp>` prompt where you can browse the files on Roihu and
download them to your local computer. The most commonly used commands are:

|Command             |Description|
|--------------------|-----------|
|`help`              |List all available commands (note that only 'read-only' options work for Roihu)|
|`pwd`, `cd`, `ls`   |Show, change and list the remote directory on Roihu|
|`lpwd`, `lcd`, `lls`|Show, change and list the local directory on your computer|
|`get <filename>`          |Download a file to the current local directory|
|`get -r <directory>`  |Download a directory and its contents|
|`get -a <filename>`       |Resume an interrupted download|
|`exit`              |Close the session|

For example, to download the file `results.tar.gz` from the scratch directory of
project `project_2001234` to the directory `~/data` on your local computer, run:

```text
$ sftp <username>@sftp.roihu.csc.fi
sftp> cd /scratch/project_2001234
sftp> ls
results.tar.gz  run1  run2
sftp> lcd ~/data
sftp> get results.tar.gz
sftp> exit
```

Commands that would change files on Roihu, such as `put`, `rm`, `mkdir` and
`rename`, fail because the server is read-only.

## Using sftp in batch mode

To run `sftp` non-interactively, for example in a script, write the commands
into a file and pass it with the `-b` option. For example, to copy the directory `run1` and file `results.tar.gz` from Roihu to the directory `data` on your local computer, create a file `download.txt` with the following content in your local directory:

```text
cd /scratch/project_2001234
lcd ~/data
get -r run1
get results.tar.gz
```

and run:

```bash
sftp -b download.txt <username>@sftp.roihu.csc.fi
```

You can also give the commands through standard input:

```bash
sftp -b - <username>@sftp.roihu.csc.fi <<EOF
get /scratch/project_2001234/results.tar.gz
EOF
```

In batch mode, `sftp` stops at the first command that fails. To continue even
if a command fails, prefix it with `-`, e.g.  
`- get missing_file.txt` .

Batch mode cannot ask for passphrases, so your SSH key must be added into your
SSH agent and your SSH certificate must be valid before you run the command.

## Using scp

You can also download files from `sftp.roihu.csc.fi` with `scp`. For example,
to copy the directory `/scratch/project_2001234/run1` to the current directory
on your local computer:

```bash
scp -r <username>@sftp.roihu.csc.fi:/scratch/project_2001234/run1 .
```
See [Copying files using scp](scp.md) for more on using `scp`. Note that only
downloads work with `sftp.roihu.csc.fi`.

## Using Rclone

Rclone also supports sftp as a backend. Note that only downloads work with `sftp.roihu.csc.fi`.

Creating an example configuration: 

```bash
rclone config create roihu_sftp sftp \
host=sftp.roihu.csc.fi \
user=<YOUR_ROIHU_USER> \
port=22 \
key_file=~/.ssh/id_rsa \
pubkey_file=~/.ssh/id_rsa-cert.pub \
shell_type=none
```
Or directly in the rclone configuration

```
[roihu_sftp]
type = sftp
host = sftp.roihu.csc.fi
user = <YOUR_ROIHU_USER>
port = 22
key_file = ~/.ssh/id_rsa
shell_type = none
pubkey_file = ~/.ssh/id_rsa-cert.pub
```
The endpoint can then be used with `rclone <command> roihu_sftp:<path>` e.g.

```
rclone lsd roihu_sftp:/scratch/project_2001234
```

