# Fine-tuning LLMs

This guide discusses fine-tuning large language models (LLMs) on CSC's
supercomputers.  
It is part of the [LLM section](index.md) of our [Machine learning
guide](../index.md).

## Example code

We have a [git repository with some example scripts for doing LLM
fine-tuning on Roihu or LUMI][llm-fine-tuning-examples]. The example
uses the [Hugging Face (HF) libraries][hf-docs] and in particular the HF
Trainer to train a given model (taken from the HF model repositories)
with the IMDb movie review dataset. The task itself might not make
much sense, it's just used to demonstrate the technical task of
fine-tuning a model with a given dataset.

The examples, by default, use the [EleutherAI/gpt-neo-1.3B][gpt-neo] model,
as it would fit into the memory of a single GPU in Puhti (CSC's
previous supercomputer). Given that it's a 1.37 billion parameter
model with 32 bit weights, according to our rule-of-thumb, mentioned
above, it might require up to 1.37x4x6 = 32 GB of memory for training,
so it would just fit into the 32 GB maximum of Puhti's V100 (if we're
lucky).

The repository has basic launch scripts for Roihu and LUMI for a
single GPU, a full node (4 GPUs on Roihu and 8 GPUs on LUMI) and two
full nodes (8 respectively 16 GPUs). 

The basic multi-GPU versions are all using PyTorch Distributed Data
Parallel (DDP) mode, in which each GPU has a full copy of the
model. Only the training data is distributed across the different
GPUs. This means that the full model must fit into a single GPU.

## GPU memory

For training a lot more memory is needed as not only the model, but
also the optimizer states, gradients and activations need to be
stored. As a *very* rough estimate, around 4-6x the model size (in GB)
is needed for fine-tuning a model, but this depends a lot on the
details. So for our example 30B parameter fp16 model, it might require
60 GB x 6 = 360 GB of GPU memory for training! We'll discuss ways to
solve this problem in the sections below. See the [Transformer Math
101 blog post by EleutherAI for more details][transformer-math].


## Using PEFT and LoRA

If your model would fit into the GPU memory, it is still possible that
all the extra memory needed by the overhead of the fine-tuning process
will not fit (you will notice this quickly as the program crashes with
a CUDA or ROCm out-of-memory error!). Then the solution may be to use
the [Parameter Efficient Fine-Tuning (PEFT)][peft] library which trains a
smaller number of extra parameters, which reduces the training
overhead a substantially. PEFT supports many methods including
[LoRA](https://arxiv.org/abs/2106.09685) and
[QLoRA](https://arxiv.org/abs/2305.14314).

PEFT will typically have about 10% of the original number of
parameters, but the amount of GPU memory saved varies depending on the
situation. We have seen savings from 5% to 60%.

PEFT is very easy to enable, see the [PEFT quicktour][peft-quicktour] for an
example. PEFT can be enabled in the example above simply by adding the
flag `--peft`. It might pay to [dig a bit deeper into the best
parameters for using LoRA for example][lora-tips].


## Using Accelerate and FSDP

For larger models that do not fit into the GPU memory (even for
inference), you need to use an approach that splits the actual model
(and the training overhead) over multiple GPUs. We can no longer
retain a full copy of the model in each GPU.

A good approach, which is supported natively in PyTorch is [Fully
Sharded Data Parallel (FSDP)][fsdp]. In FSDP the model parameters,
gradients and optimizer states are not stored completely in each GPU,
but are split up (sharded) between all GPUs and only gathered together
as needed in the current stage of the training.

Perhaps the easiest way to take FSDP into use for large language models
is to use Hugging Face's Accelerate framework. No changes are needed
to the PyTorch script, one only needs to change to the `accelerate`
launcher. [Our GitHub repository][llm-fine-tuning-examples] has example scripts for launching
on one or two full nodes on Roihu:

- [`run-finetuning-roihu-gpu4-accelerate.sh`](https://github.com/CSCfi/llm-fine-tuning-examples/blob/master/run-finetuning-roihu-gpu4-accelerate.sh) - fine-tuning on Roihu with one full node using Accelerate
- [`run-finetuning-roihu-gpu8-accelerate.sh`](https://github.com/CSCfi/llm-fine-tuning-examples/blob/master/run-finetuning-roihu-gpu8-accelerate.sh) - fine-tuning on Roihu with two full nodes using Accelerate

(The repository also has scripts for LUMI if you check the [file
listing][llm-fine-tuning-examples].)

Our [Multi-GPU and multi-node ML guide](../multi.md#accelerate) also
has Slurm script examples for using Accelerate with FSDP.

There are two things to note when using Accelerate: 

1. The `accelerate` launcher expects to have a configuration YAML
   file. We have provided two examples in the GitHub repository,
   `accelerate_config.yaml` for a basic example and
   `accelerate_config_fsdp.yaml` for using FSDP. These configs use
   reasonable default parameters, but it might be useful to tweak
   those, especially [take a look at FSDP's parameters][fsdp-docs].

2. For multi-node runs you need to launch the `accelerate` launcher
   separately on each node with the `--machine_rank` argument set
   according to the rank of the node (0=first node, 1=second node
   etc). We can use the `$SLURM_NODEID` variable to set this, but we
   need to use a shell trick so that it isn't evaluated until it
   actually runs in the specific node. (See the script
   [`run-finetuning-roihu-gpu8-accelerate.sh`](https://github.com/CSCfi/llm-fine-tuning-examples/blob/master/run-finetuning-roihu-gpu8-accelerate.sh)
   for an example of how this can be done.)

You can also use PEFT (LoRA) with Accelerate with the `--peft` in our
example script.

## Alternative trainers

An alternative to the standard Hugging Face Trainer for fine-tuning
LLMs is the
[SFTTrainer](https://huggingface.co/docs/trl/main/en/sft_trainer) from
the [TRL](https://huggingface.co/docs/trl/index) library. These are
not covered in this guide. We recommend checking for example [this
fine-tuning guide from Hugging
Face](https://huggingface.co/blog/mlabonne/sft-llama3), which also
covers the [Unsloth library](https://github.com/unslothai/unsloth).

## A fine-tuning example with climate data

A practical fine-tuning example is provided in our
[repository](https://github.com/CSCfi/climate-llm-finetuning). The
example focuses on utilizing climate-related scientific articles from
[Copernicus](https://publications.copernicus.org/open-access_journals/open_access_journals_a_z.html)
to fine-tune smaller sized LLMs (in this case, Llama-3.1-8B-Instruct
model).

## Reinforcement learning with LLMs

Example scripts for reinforcement learning with LLMs are available in
the [reinforcement learning fine-tuning repository][RL-EXAMPLES]. The
examples use [`verl`][VERL], an open-source framework for reinforcement
learning post-training of LLMs. `verl` supports many existing LLM
frameworks and the examples use [FSDP2][FSDP2] or [Megatron][MEGATRON]
for model training and [vLLM][12] for generating responses.

The examples demonstrate reinforcement learning with verifiable rewards
(RLVR) using the GRPO algorithm. They fine-tune [Qwen3-0.6B][QWEN3-0P6B]
and [Qwen3-8B][QWEN3-8B] models on the [GSM8K mathematics dataset][GSM8K].
The repository includes environment setup and Slurm scripts for running
the examples on one and two LUMI nodes.


[transformer-math]: https://blog.eleuther.ai/transformer-math/
[llm-fine-tuning-examples]: https://github.com/CSCfi/llm-fine-tuning-examples
[hf-docs]: https://huggingface.co/docs/transformers/en/index
[gpt-neo]: https://huggingface.co/EleutherAI/gpt-neo-1.3B
[peft]: https://huggingface.co/docs/peft/index
[peft-quicktour]: https://huggingface.co/docs/peft/quicktour
[fsdp]: https://pytorch.org/blog/introducing-pytorch-fully-sharded-data-parallel-api/
[lora-tips]: https://magazine.sebastianraschka.com/p/practical-tips-for-finetuning-llms
[fsdp-docs]: https://huggingface.co/docs/transformers/fsdp
[RL-EXAMPLES]: https://github.com/CSCfi/llm-rl-fine-tuning-examples
[VERL]: https://verl.readthedocs.io/en/latest/
[FSDP2]: https://docs.pytorch.org/tutorials/intermediate/FSDP_tutorial.html
[MEGATRON]: https://docs.nvidia.com/megatron-core/developer-guide/latest/
[QWEN3-0P6B]: https://huggingface.co/Qwen/Qwen3-0.6B
[QWEN3-8B]: https://huggingface.co/Qwen/Qwen3-8B
[GSM8K]: https://huggingface.co/datasets/openai/gsm8k
[vllm]: https://docs.vllm.ai/en/latest/
