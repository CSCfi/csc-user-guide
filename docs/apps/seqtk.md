---
tags:
  - Free
catalog:
  name: Seqtk
  description: Tool for processing sequences in the FASTA or FASTQ format
  license_type: Free
  disciplines:
    - Biosciences
  available_on:
    - Roihu
---

# Seqtk

Seqtk is a fast and lightweight tool for processing sequences in the FASTA or FASTQ format. It seamlessly parses both FASTA and FASTQ files which can also be optionally compressed by gzip.

[TOC]

## License

Free to use and open source under [MIT License](https://github.com/lh3/seqtk/blob/master/LICENSE).

## Available

* Roihu-CPU: 1.4, via the `bio-apps` module.

## Usage

Seqtk is part of the [bio-apps](bio-apps.md) collection on Roihu. Load the
bio-apps module tree and then the Seqtk module:

```bash
module load bio-apps/v202603
module load seqtk/1.4
```

`seqtk` command syntax is:

```bash
seqtk <command> <arguments>
```

The available Seqtk commands are:

|Command | Function |
|--------|----------------------------------|
|`seq`     |common transformation of FASTA/Q |
|`comp`    |get the nucleotide composition of FASTA/Q |
|`sample`  |sub-sample sequences |
|`subseq`  |extract subsequences from FASTA/Q  |
|`fqchk`   |fastq QC (base/quality summary)  |
|`mergepe` |interleave two PE FASTA/Q files |
|`trimfq`  |trim FASTQ using the Phred algorithm |
|`hety`    |regional heterozygosity |
|`gc`      |identify high- or low-GC regions |
|`mutfa`   |point mutate FASTA at specified positions |
|`mergefa` |merge two FASTA/Q files |
|`famask`  |apply an X-coded FASTA to a source FASTA |
|`dropse`  |drop unpaired from interleaved PE FASTA/Q |<!-- codespell:ignore dropse -->
|`rename`  |rename sequence names |
|`randbase`|choose a random base from hets |
|`cutN`    |cut sequence at long N |
|`listhet` |extract the position of each het |

### Examples

Convert FASTQ to FASTA:

```bash
seqtk seq -a in.fq.gz > out.fa
```

Extract sequences with names in file `name.lst`, one sequence name per line:

```bash
seqtk subseq in.fq name.lst > out.fq
```

Extract sequences in regions contained in file `reg.bed`:

```bash
seqtk subseq in.fa reg.bed > out.fa
```

Run seqtk in an [interactive session](../supercomputing/running/interactive-usage.md) or as a batch job, not on the login node. See [creating a batch job script for Roihu](../supercomputing/running/creating-job-scripts-roihu.md) for more information about running batch jobs.

## Support

[CSC Service Desk](../support/contact.md)

## More information

* [Seqtk home page](https://github.com/lh3/seqtk)