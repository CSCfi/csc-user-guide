---
tags:
  - Free
catalog:
  name: mapDamage
  description: Tracks and quantifies DNA damage patterns in ancient DNA reads
  license_type: Free
  disciplines:
    - Biosciences
  available_on:
    - Roihu
---

# mapDamage

The mapDamage program tracks and quantifies the DNA damage patterns in ancient DNA
reads that have been mapped to a reference genome. It can also rescale the base qualities of
likely damaged bases, so that they have less weight in later analyses such as
genotyping.

[TOC]

## License

Free to use and open source under the [MIT License](https://github.com/ginolhac/mapDamage/blob/master/LICENSE.txt).

## Available

* Roihu-CPU: 2.2.3, via the `bio-apps` module.

## Usage

The mapDamage program is part of the [bio-apps](bio-apps.md) collection on Roihu.
Load the bio-apps module tree and then the mapDamage module:

```bash
module load bio-apps/v202603
module load mapdamage/2.2.3
```

Give mapDamage the alignments (SAM or BAM) and the reference genome the reads were
mapped to:

```bash
mapDamage -i sample.bam -r reference.fasta
```

The results are written to a folder called `results_sample` (set another name with
`-d`). It contains the misincorporation and fragment length tables, the plots
`Fragmisincorporation_plot.pdf` and `Length_plot.pdf`, and the damage parameters
from the Bayesian statistical estimation. The statistical estimation is the slowest
step. If you only need the tables and plots, skip it with `--no-stats`.

To also write a BAM file with rescaled base qualities, add `--rescale`. The rescaled
file is written to the results folder as `sample.rescaled.bam`, unless you name it
with `--rescale-out`:

```bash
mapDamage -i sample.bam -r reference.fasta --rescale
```

For alignments to a reference with many sequences, `--merge-reference-sequences`
tabulates all sequences together and saves memory and disk space. Run
`mapDamage --help` to see all options.

### Example batch script

The mapDamage program runs in one thread.

```bash
#!/bin/bash
#SBATCH --job-name=mapdamage
#SBATCH --account=<project>
#SBATCH --output=output_%j.txt
#SBATCH --error=errors_%j.txt
#SBATCH --partition=small
#SBATCH --time=06:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=1
#SBATCH --mem=8G

module load bio-apps/v202603
module load mapdamage/2.2.3

mapDamage -i sample.bam -r reference.fasta --rescale
```

Replace `<project>` with your CSC project (for example `project_2001234`).

See [creating a batch job script for Roihu](../supercomputing/running/creating-job-scripts-roihu.md) for more information about running batch jobs.

## Support

[CSC Service Desk](../support/contact.md)

## More information

* [mapDamage documentation](https://ginolhac.github.io/mapDamage/)
* [mapDamage GitHub repository](https://github.com/ginolhac/mapDamage)
* [Jónsson, H., Ginolhac, A., Schubert, M., Johnson, P. L. F. & Orlando, L. (2013). mapDamage2.0: fast approximate Bayesian estimates of ancient DNA damage parameters. Bioinformatics 29(13), 1682–1684](https://doi.org/10.1093/bioinformatics/btt193)
