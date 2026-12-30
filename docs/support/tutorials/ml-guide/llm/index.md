---
title: Working with LLMs
---

# Working with large language models on supercomputers

This guide discusses how to use and train large language models (LLMs)
on CSC's supercomputers.  
It is part of our [Machine learning guide](index.md).

## LLM guide subsections

- [LLM inference as batch processing](inference.md)

- [LLMs and GPU memory](gpu-memory.md)

- [Quantization in LLMs](quantization.md)

- [Post-training LLMs](finetune_reorgnized.md)


## LLM life-cycle

```mermaid
flowchart LR
    Pre-training --> Post-training --> Inference
```

### Inference

Inference refers to actually *using an LLM* to perform other tasks,
such as extracting information or summarizing text.

CSC offers a few options for LLM inference depending on your needs and
use case:

- [**Aitta** is an LLM inference service maintained by CSC][Aitta]
  that offers open-weight models through an OpenAI compatible API and
  a simple chat interface. Aitta is easy to use as CSC takes care of
  all the technical details of running the service, however you are
  limited to the models available in Aitta. Aitta currently requires
  that the user has a LUMI account and an active LUMI project. We have
  plans to offer Aitta on Roihu in the future.
  
    See also [Aitta's documentation][Aitta-docs].
  
- [**LLM inference as batch processing**](inference.md) on Roihu or
  LUMI. By running your own LLM on a supercomputer you have more
  control over what models to use, however more technical skills are
  required. This approach is intended for batch processing and not for
  running an interactive chat service.
  
An important topic in inference is [Quantization in LLMs](quantization.md).


#### Retrieval-augmented generation (RAG)

[Retrieval-augmented generation (RAG)][RAG] can be considered a
specific form of inference. RAG is a way of using a pre-trained large
language model together with the user's own dataset without needing
any computationally expensive fine-tuning or retraining of the model.
In brief, this works by performing a search on the dataset and using
the top results as additional context for the language model.

In RAG the search is a critical part of the system, as a failed search
will give the LLM the wrong context, which easily causes the LLM to
generate irrelevant information. For efficient search one can utilize
embedding models and fast vector search methods. See our [RAG-60K
repository][RAG-60K] for an example of how to utilize supercomputers
to prepare a Faiss vector store using popular embedding models.

### Post-training

Post-training (sometimes referred to as “alignment”) is a key component of modern LLMs, and the way to “teach” models how to answer in a way that humans like, and how to reason. Common post-training methods are:
* Supervised fine-tuning (SFT) trains the LLM on a dataset of examples, in order to adapt it to specific tasks, such as answering questions, or to specific domains, for example medical or literature. Instruction fine-tuning is one of the most common SFT methods, where the examples are instructions with their desired responses.
* Direct Preference Optimization (DPO) trains the LLM on pairs of better and worse responses to the same prompt, so that it learns to favor the better ones.
* Reinforcement learning (RL) trains the LLM on a reward calculated from its own responses. In reinforcement learning from human feedback (RLHF) the reward comes from a model trained on human preferences. In reinforcement learning with verifiable rewards (RLVR) it comes from an automatic check, for example whether the answer to a mathematics problem is correct.

These methods are often combined, for example SFT followed by preference optimization or RL. Our post-training guide covers some common fine-tuning methods and examples. The following subsection may be relevant for post-tuning:

- [Post-training LLMs](finetune_reorgnized.md)


### Pre-training

Pre-training (what used to be called just "training") means training
an LLM neural network model from scratch in order to predict the next
word (or token). As the models are so large and expensive to train,
this is typically only done by a few large companies or big research
projects such as [OpenEuroLLM](https://www.openeurollm.eu/) and
[ELLIOT](https://elliot-ai.eu/).


[RAG]: https://en.wikipedia.org/wiki/Retrieval-augmented_generation
[RAG-60K]: https://github.com/CSCfi/RAG-60K/tree/main
[Aitta]: https://aitta.csc.fi/public
[Aitta-docs]: https://docs.lumi-supercomputer.eu/laif/inference/aitta/

