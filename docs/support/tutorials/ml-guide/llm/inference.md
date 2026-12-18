# LLM batch processing on supercomputers

This guide discusses large language model (LLM) inference on CSC's
supercomputers. It is part of the [LLM section](index.md) of our
[Machine learning guide](../index.md).

## LLMs and GPU memory

In order to use an LLM with a GPU, the model needs to be loaded into
the GPU memory (VRAM). LLMs can be very large and here the size of the
GPU memory becomes critical. You can refer to [our table of GPU
stats](../gpu.md) for the full details, but our current supercomputer
GPUs have VRAM memory as follows:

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

## Simple one-off LLM calls from Python

If you have an existing Python program, the simplest way to run
inference on an LLM model is using the Hugging Face library. Our
[example git repository][2] has an inference example in
`inference-demo.py` and `run-inference-roihu.sh`. If your model
doesn't fit into a single GPU, you can simple reserve more GPUs and
then let Hugging Face sort it out by setting `device_map='auto'` when
loading the model, for example:

```python
model_name = 'meta-llama/Meta-Llama-3.1-8B'
model = AutoModelForCausalLM.from_pretrained(model_name, device_map='auto')
```


## Inference with vLLM

[vLLM][vllm] is a library for running LLM inference. vLLM supports
[offline batched inference][vllm-batched] which is the mode most suitable for
running in a supercomputer. This runs just as a normal Python batch
job.

Here is a user-contributed example for processing a big dataset with
vLLM efficiently: <https://github.com/TurkuNLP/ECCO-ocr-large-run>.

In some situations there may be a need for an OpenAI API-compatible
server, for example when interfacing with other programs. Our
[`ai-inference-examples` repository][ai-inference-examples] contains example scripts for
running vLLM on Roihu and LUMI. It also includes example how to query
the vLLM server with prompts once it is running.


## Inference with Ollama

[Ollama][] is another library for running an LLM inference service,
however, for most cases we would recommend using vLLM as it is a more
efficient implementation. Ollama has been designed to run as a
service, and is thus not directly suited to running as a batch job on
supercomputers. However, it can be run as part of a batch job by
starting the service at the start of the job, and stopping when the
job ends.

First, you can install Ollama into your project folder like this:

```bash
cd /projappl/project_2001234  # replace with the appropriate path for you
mkdir ollama
cd ollama
wget https://ollama.com/download/ollama-linux-amd64.tar.zst
tar -xf ollama-linux-amd64.tar.zst
rm ollama-linux-amd64.tar.zst
```

<!-- FIXME: update this for Roihu! -->

On LUMI you have to do this additionally (in the same directory as
above). Note that with the additional ROCm files, the installation
takes 14 GB of disk space!

```bash
wget https://ollama.com/download/ollama-linux-amd64-rocm.tar.zst
tar xf ollama-linux-amd64-rocm.tar.zst
rm ollama-linux-amd64-rocm.tar.zst
```

<!-- FIXME: check if this is still correct for LUMI -->

In your batch job you then just need to start the service with `ollama
serve`. After that your job can access the API in `localhost` at port
`11434`.  It's also a good idea to setup the environment variable
`OLLAMA_MODELS` to point to the project scratch, as it will otherwise
download huge model files to your home directory.  See our [example
Slurm script `run-ollama.sh` for running with Ollama][run-ollama].

The [`ai-inference-examples`][ai-inference-examples] repository also has some examples of
running Ollama.

[run-ollama]: https://github.com/CSCfi/machine-learning-scripts/blob/master/slurm/run-ollama.sh
[vllm]: https://docs.vllm.ai/en/latest/
[vllm-batched]: https://docs.vllm.ai/en/latest/getting_started/quickstart.html#offline-batched-inference
[ai-inference-examples]: https://github.com/CSCfi/ai-inference-examples
[Ollama]: https://ollama.com/
[transformer-math]: https://blog.eleuther.ai/transformer-math/
