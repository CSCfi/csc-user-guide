# LLMs and GPU memory

In order to use a large language model (LLM) with a GPU, the model
needs to be loaded into the GPU memory (VRAM). LLMs can be very large
and here the size of the GPU memory becomes critical. You can refer to
[our table of GPU stats](../gpu.md) for the full details, but our
current supercomputer GPUs have VRAM memory as follows:

- 64 GB on LUMI (single GCD of an AMD MI250x)
- 96 GB on Roihu-GPU (NVIDIA GH200)

The model size in memory depends on how the weights are
stored. Typically a regular floating point value in a computer is
stored in a format called `fp32`, which uses 32 bits of memory, or 4
bytes (remember 8 bits = 1 byte). In deep learning, 16 bit floating
point formats (`fp16` or `bf16`) have been used for a long time to
speed up part of the computation. These use 2 bytes of memory per
weight. Recently, as model sizes have grown, even lower-precision
formats, going down to 8 or even 4 bits, have become more common.

The process of converting the weights and activations of a neural
network model to a lower precision, while minimizing the impact on
accuracy is called quantization. If you are unfamiliar with
quantization, see our [quantization tutorial](quantization.md).

The model size in memory is then calculated as `B * N` where:

- `B` is the number of bytes needed for storing a single parameter
  (weight)
- `N` is the number of parameters

For example a 30 billion parameter model with `fp16` takes up 60 GB of
memory (`2 bytes * 30 * 10^9 = 60 GB`). In practice [for inference
there's up to 20% overhead][transformer-math] so you might actually
need around 70 GB of memory, and thus even a single GCD in LUMI might
not be enough for our example model.

## GPU memory in training 

For training a lot more memory is needed as not only the model, but
also the optimizer states, gradients and activations need to be
stored. As a *very* rough estimate, around 4-6x the model size (in GB)
is needed for fine-tuning a model, but this depends a lot on the
details. So for our example 30B parameter fp16 model, it might require
60 GB x 6 = 360 GB of GPU memory for training! We'll discuss ways to
solve this problem in the sections below. See the [Transformer Math
101 blog post by EleutherAI for more details][transformer-math].
