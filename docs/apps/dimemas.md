---
tags:
  - Free
catalog:
  name: Dimemas
  description: Network simulator for message-passing programs
  disciplines:
    - Miscellaneous
  license_type: Free
  unchecked: true
  available_on:
    - Roihu
---

# Dimemas

[Dimemas](https://tools.bsc.es/dimemas) is an open-source performance
simulator for message-passing programs, developed at the Barcelona
Supercomputing Center (BSC). It replays an MPI trace recorded with
[Extrae](./extrae.md) on a simple model of a parallel machine, in which
you can change network latency and bandwidth, processor speed and how
processes are placed on nodes.

Dimemas is useful for investigating how much of your program's runtime
is due to load imbalance, and how big of an effect the underlying network
has on your program's performance.

Dimemas writes the simulated run as a new Paraver trace, which can be
compared with the original Extrae trace in [Paraver](https://tools.bsc.es/paraver).

## Available

* Roihu-CPU: 5.6.0

The module also provides `prv2dim`, which converts Paraver traces to the
Dimemas format, and `DimemasGUI`, a graphical editor for Dimemas
configuration files.

## License

Dimemas is distributed under the GNU Lesser General Public License (LGPL) 2.1.
Usage is possible for both academic and commercial purposes.

## Usage

Using Dimemas involves four steps:

1. Recording an MPI trace of the application with [Extrae](./extrae.md)
2. Converting the trace to the Dimemas format
3. Describing the target machine in a configuration file
4. Running the simulation and comparing the results

### Loading the module

Load Dimemas with:

```bash
module load dimemas
```

### Converting the trace

Dimemas uses its own trace format. Convert a Paraver trace produced by Extrae
with `prv2dim`:

```bash
prv2dim -p my_app.prv -d my_app.dim
```

### Machine configuration

The target machine is described in a configuration file. Dimemas comes with
two examples, `ideal.cfg` and `random.cfg`. Copy one as a starting point:

```bash
DIMEMAS_ROOT=$(dirname $(dirname $(which Dimemas)))
cp $DIMEMAS_ROOT/share/cfgs/ideal.cfg my_machine.cfg
```

`ideal.cfg` describes an ideal network, in which messages take no time,
with one MPI task per node. The beginning of the file documents every
field. The most important settings are in three lines near the end of
the file. For example, a network with 1 µs latency and 20000 MB/s
bandwidth between nodes looks like this:

```text
"environment information" {"", 0, "", 1024, 20000.0, 0, 1};;
"multi node information" {0, 1024, "", 32, 1.0, 0.0000005, 50000.0, 1, 1, 0, 0.000001, 1, 1, 0.0};;
"predefined mapping information" {"1 TASKS_PER_NODE"};;
```

| Line | Field | Meaning |
|------|-------|---------|
| `environment information` | 5th | Bandwidth between nodes in MB/s (`0.0` = instantaneous) |
| `multi node information` | 4th | Number of processors per node |
| `multi node information` | 5th | Processor speed relative to the traced run (`2.0` = computation twice as fast) |
| `multi node information` | 6th and 7th | Latency (s) and bandwidth (MB/s) within a node |
| `multi node information` | 11th | Latency (s) between nodes |
| `predefined mapping information` | | Placement of tasks, e.g. `"1 TASKS_PER_NODE"`, `"4 TASKS_PER_NODE"` or `"FILL_NODES"` |

### Running the simulation

Run Dimemas with the converted trace and the configuration file. The option
`-p` writes the simulated run as a Paraver trace:

```bash
Dimemas --dim my_app.dim -p my_app_sim.prv --config-file my_machine.cfg
```

At the end, Dimemas prints the simulated run time:

```text
Execution time:	1.523282965
```

Dimemas runs as a single process. Small traces can be simulated in a few
seconds, but for large traces use a batch job or an
[interactive session](../supercomputing/running/interactive-usage.md).

### Example: sensitivity to network bandwidth

To study how the run time depends on bandwidth, write a placeholder in the
configuration file and simulate several values. In `my_machine.cfg`,
replace the bandwidth in the `environment information` line with `@BW@`:

```text
"environment information" {"", 0, "", 1024, @BW@, 0, 1};;
```

and run:

```bash
for bw in 0.0 25000.0 12500.0 1000.0 100.0; do
    sed "s/@BW@/$bw/" my_machine.cfg > bw_$bw.cfg
    t=$(Dimemas --dim my_app.dim -p sim_bw_$bw.prv --config-file bw_$bw.cfg 2>&1 \
        | awk '/Execution time/ {print $3}')
    echo "bandwidth $bw MB/s: $t s"
done
```

Bandwidth `0.0` means instantaneous communication.

### Interpreting the results

* The difference between the traced run and the simulation with an ideal
  network is the time caused by network latency and bandwidth.
* Time that remains in MPI with the ideal network is caused by load
  imbalance or by dependencies between processes, and a faster network
  will not remove it.
* If the run time grows strongly when bandwidth or latency is reduced, the
  application is sensitive to network performance, for example to the
  placement of its processes.

Open the original and the simulated traces in Paraver to see where the
time changes. Copy the `.prv`, `.pcf` and `.row` files of both traces.

<!-- TODO: link to the Paraver page when the Paraver module is added to Roihu -->

## Editing configurations with DimemasGUI

`DimemasGUI` is a graphical editor for Dimemas configuration files. It needs a
graphical session, for example a
[desktop session in the web interface](../supercomputing/webinterface/desktop.md).
In a terminal in the desktop session, start it with:

```bash
module load dimemas
DimemasGUI &
```

Use the *Configuration* menu:

* *Load configuration* opens an existing `.cfg` file.
* *Configure target machine* opens the settings by section: environment,
  nodes, mapping, and so on.
* *Select tracefile...* selects a `.dim` trace and shows its number of tasks.
* *Save configuration* writes the configuration file.

The GUI does not start simulations. Run `Dimemas` from the command line with
the saved configuration file, as shown above.

## More information

- [Dimemas home page](https://tools.bsc.es/dimemas)
- [Dimemas hands-on (PDF)](https://git.tools.bsc.es/sites/default/files/documentation/slides/Dimemas-Hands-On.pdf)
- [BSC tools documentation](https://tools.bsc.es/node/40)
- [POP Online training](https://pop-coe.eu/further-information/online-training) (Extrae, Paraver tutorials, includes a short section on Dimemas)