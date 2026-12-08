---
tags:
  - Free
catalog:
  name: Topaz
  description: Particle picking and denoising of cryo-EM images with neural networks
  license_type: Free
  disciplines:
    - Biosciences
  available_on:
    - Roihu
---

# Topaz

Topaz picks particles in cryo-electron microscopy (cryo-EM) micrographs with
convolutional neural networks trained from positive and unlabeled examples. It also
denoises micrographs and tomograms with deep denoising models. On Roihu it is
provided for the GH200 GPU nodes.

[TOC]

## License

Free to use and open source under the [GNU General Public License v3.0](https://github.com/tbepler/topaz/blob/master/LICENSE).

## Available

* Roihu-GPU: 0.3.21, via the `bio-apps` module (GPU nodes only).

Topaz runs on the Roihu GPU (GH200) nodes. Log in to `roihu-gpu.csc.fi` and load the
modules there so you get the GPU build.

## Usage

Topaz is part of the [bio-apps](bio-apps.md) collection on Roihu. Load the bio-apps
module tree and then the Topaz module:

```bash
module load bio-apps/v202603
module load topaz/0.3.21
```

The steps of the analysis are subcommands of the `topaz` command. Run `topaz --help`
to list them and `topaz <command> --help` to see the options of each. The pretrained
particle picking and denoising models are included in the installation.

The `topaz extract`, `topaz train` and `topaz denoise` commands run on the first GPU
of the job by default (`-d 0`). Set `-d -1` to run them on the CPU.

!!! warning "Run Topaz on a GPU node"
    The Roihu-GPU login nodes (`roihu-gpu.csc.fi`) have no GPUs. Without a GPU, Topaz
    does not stop with an error. It falls back to the CPU, which is much slower, and
    most commands only print a warning about it. Run Topaz in batch jobs on a GPU
    partition (see the [example batch script](#example-batch-script)). For short
    tests, you can also start an interactive GPU session with
    [`sinteractive`](../supercomputing/running/interactive-usage.md).

### Preprocessing

Downsample and normalize the micrographs before picking:

```bash
topaz preprocess -s 4 -o processed/ raw/*.mrc
```

The `-s` option sets the downsampling factor and `-o` the output directory.
Preprocessing runs on the CPU, and `-t` sets the number of parallel processes.

### Picking particles

Pick the particles from the preprocessed micrographs:

```bash
topaz extract -r 14 -x 4 -o particles.txt processed/*.mrc
```

Without `-m`, Topaz uses its pretrained `resnet16` model. The `-r` option sets the
extraction radius in pixels of the downsampled micrographs, usually about the
radius of the particles, and `-x` scales the coordinates back up to the original
micrographs. The micrographs are scored on the GPU, and the particles are then
extracted from the scores on the CPU, by default in one process. Set
`--num-workers` to extract from several micrographs in parallel. Each particle gets
a score. The `topaz convert` command keeps the
particles above a score threshold with `-t`, and writes them in another format, for
example a STAR file, with `--to star`.

### Training a model

To train a model on particles you have picked yourself, first scale their
coordinates to the downsampled micrographs. The coordinate file is tab-delimited
with the columns `image_name`, `x_coord` and `y_coord`. Then train the model and
pick the particles with it:

```bash
topaz convert -s 4 -o processed/particles.txt particles.txt
mkdir -p models
topaz train -n 300 --train-images processed/ --train-targets processed/particles.txt \
    --save-prefix models/model -o models/training.txt
topaz extract -r 14 -x 4 -m models/model_epoch10.sav -o predicted.txt processed/*.mrc
```

The `-n` option is the expected number of particles per micrograph. The model is
saved after each epoch (10 by default, set with `--num-epochs`), and
`models/training.txt` reports the training metrics of each epoch. To also get test
metrics, give a held-out set of micrographs and their particles with
`--test-images` and `--test-targets`.

### Denoising

Denoise micrographs with the pretrained `unet` model:

```bash
topaz denoise -o denoised/ raw/*.mrc
```

For tomograms, use `topaz denoise3d`, which uses the pretrained `unet-3d` model and
by default all the GPUs of the job.

### Example batch script

The script below preprocesses the micrographs and picks the particles with the
pretrained model on one GPU:

```bash
#!/bin/bash
#SBATCH --job-name=topaz
#SBATCH --account=<project>
#SBATCH --output=output_%j.txt
#SBATCH --error=errors_%j.txt
#SBATCH --partition=gpumedium
#SBATCH --time=04:00:00
#SBATCH --nodes=1
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=16
#SBATCH --gres=gpu:gh200:1

module load bio-apps/v202603
module load topaz/0.3.21

topaz preprocess -s 4 -t $SLURM_CPUS_PER_TASK -o processed/ raw/*.mrc
topaz extract -r 14 -x 4 --num-workers $SLURM_CPUS_PER_TASK -o particles.txt processed/*.mrc
```

Replace `<project>` with your CSC project (for example `project_2001234`).

See [creating a batch job script for Roihu](../supercomputing/running/creating-job-scripts-roihu.md) for more information about running batch jobs, and the [GPU partitions](../supercomputing/running/batch-job-partitions.md#roihu-gpu-partitions) for available GPU resources.

## Support

[CSC Service Desk](../support/contact.md)

## More information

* [Topaz documentation](https://topaz-em.readthedocs.io/)
* [Topaz GitHub repository](https://github.com/tbepler/topaz)
* [Bepler, T., Morin, A., Rapp, M., Brasch, J., Shapiro, L., Noble, A. J. & Berger, B. (2019). Positive-unlabeled convolutional neural networks for particle picking in cryo-electron micrographs. Nature Methods 16, 1153–1160](https://doi.org/10.1038/s41592-019-0575-8)
* [Bepler, T., Kelley, K., Noble, A. J. & Berger, B. (2020). Topaz-Denoise: general deep denoising models for cryoEM and cryoET. Nature Communications 11, 5208](https://doi.org/10.1038/s41467-020-18952-1)
