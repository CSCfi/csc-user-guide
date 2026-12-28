---
tags:
  - Free
catalog:
  name: Subread
  description: Read alignment and read counting for RNA-seq and DNA-seq data
  license_type: Free
  disciplines:
    - Biosciences
  available_on:
    - Roihu
---

# Subread

Subread is a toolkit for processing next-generation sequencing reads. It includes
the Subread aligner for RNA-seq and DNA-seq reads, the Subjunc aligner, which also
detects exon–exon junctions in RNA-seq reads, the Sublong aligner for long reads,
and featureCounts, which counts the reads that map to genes or other genomic
features.

[TOC]

## License

Free to use and open source under the [GNU General Public License v3.0](https://www.gnu.org/licenses/gpl-3.0.html).

## Available

* Roihu-CPU: 2.1.1, via the `bio-apps` module.

## Usage

Subread is part of the [bio-apps](bio-apps.md) collection on Roihu. Load the
bio-apps module tree and then the Subread module:

```bash
module load bio-apps/v202603
module load subread/2.1.1
```

The `-T` option of the aligners and featureCounts sets the number of threads, from
1 to 32. The default is one thread.

### Building an index

The aligners map the reads against an index of the reference genome. Build the
index with `subread-buildindex`:

```bash
subread-buildindex -o my_index genome.fa
```

By default, this builds a gapped index, which for a human genome needs about 5.7 GB
of memory to build and 8.2 GB to map with. A full index, built with `-F`, makes the
mapping faster but needs about 15 GB of memory to build and 17.8 GB to map with.
The Sublong aligner needs a full index in one block, built with `-F -B`.

### Aligning reads

```bash
subread-align -t 0 -T 8 -i my_index -r reads_1.fastq.gz -R reads_2.fastq.gz -o sample.bam
```

The `-t` option is required and gives the type of the data: `0` for RNA-seq and `1`
for DNA-seq. Leave out `-R` for single-end reads. The output is a BAM file with the
reads in the same order as in the input. Add `--sortReadsByCoordinates` to sort
them by their mapping coordinates.

For RNA-seq reads, the Subread aligner finds the mapping location of reads that
span exon–exon junctions but soft-clips the part it can't align. This is enough for
gene-level expression analysis. To also detect the junctions and fully align the
reads that span them, use Subjunc:

```bash
subjunc -T 8 -i my_index -r reads_1.fastq.gz -R reads_2.fastq.gz -o sample.bam
```

### Counting reads

```bash
featureCounts -T 8 -p --countReadPairs -a annotation.gtf -o counts.txt sample1.bam sample2.bam
```

The featureCounts program counts the reads that overlap each gene in the GTF
annotation given with `-a`. By default, it counts the reads that overlap `exon`
features and sums them by `gene_id`. Change these with `-t` and `-g`. For
paired-end data, `-p --countReadPairs` counts each fragment once instead of each
read. The counts of all the BAM files are written to one table, `counts.txt`, and a
summary to `counts.txt.summary`.

### Utility programs

The utility programs of Subread, such as `flattenGTF` and `repair`, are not on the
`PATH`. Run them with their full path, for example:

```bash
$SUBREAD_INSTROOT/bin/utilities/flattenGTF -a annotation.gtf -o annotation.saf
```

### Example batch script

```bash
#!/bin/bash
#SBATCH --job-name=subread
#SBATCH --account=<project>
#SBATCH --output=output_%j.txt
#SBATCH --error=errors_%j.txt
#SBATCH --partition=small
#SBATCH --time=04:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --mem=16G

module load bio-apps/v202603
module load subread/2.1.1

subread-buildindex -o my_index genome.fa
subjunc -T $SLURM_CPUS_PER_TASK -i my_index -r reads_1.fastq.gz -R reads_2.fastq.gz -o sample.bam
featureCounts -T $SLURM_CPUS_PER_TASK -p --countReadPairs -a annotation.gtf -o counts.txt sample.bam
```

Replace `<project>` with your CSC project (for example `project_2001234`).

See [creating a batch job script for Roihu](../supercomputing/running/creating-job-scripts-roihu.md) for more information about running batch jobs.

## Support

[CSC Service Desk](../support/contact.md)

## More information

* [Subread website](https://subread.sourceforge.net/)
* [Subread users guide (PDF)](https://subread.sourceforge.net/SubreadUsersGuide.pdf)
* [Liao, Y., Smyth, G. K. & Shi, W. (2013). The Subread aligner: fast, accurate and scalable read mapping by seed-and-vote. Nucleic Acids Research 41(10), e108](https://doi.org/10.1093/nar/gkt214)
* [Liao, Y., Smyth, G. K. & Shi, W. (2014). featureCounts: an efficient general purpose program for assigning sequence reads to genomic features. Bioinformatics 30(7), 923–930](https://doi.org/10.1093/bioinformatics/btt656)
* [Liao, Y., Smyth, G. K. & Shi, W. (2019). The R package Rsubread is easier, faster, cheaper and better for alignment and quantification of RNA sequencing reads. Nucleic Acids Research 47(8), e47](https://doi.org/10.1093/nar/gkz114)
