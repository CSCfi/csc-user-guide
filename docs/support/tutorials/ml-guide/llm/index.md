---
title: Working with LLMs
---

# Working with large language models on supercomputers

This guide discusses how to use and train large language models (LLMs)
on CSC's supercomputers.  
It is part of our [Machine learning guide](index.md).

The LLM guide has the following subsections:

- [Quantization in LLMs](quantization.md)
  
- [Fine-tuning LLMs](fine-tuning.md)

- [LLM batch processing on supercomputers](inference.md)

## LLM life-cycle

```mermaid
flowchart LR
    Pre-training --> Fine-tuning --> Inference
```

### Pre-training

Pre-training (what used to be called just "training") means training
an LLM neural network model from scratch in order to predict the next
word (or token). As the models are so large and expensive to train,
this is typically only done by a few large companies or big research
projects such as [OpenEuroLLM](https://www.openeurollm.eu/) and
[ELLIOT](https://elliot-ai.eu/).

The following subsection may be relevant for pre-training:

- [Quantization in LLMs](quantization.md)


### Fine-tuning

Fine-tuning, including instruction fine-tuning, means adapting the LLM
to specific tasks, such as answering questions, or for specific
domains, for example medical literature.

The following subsections may be relevant for fine-tuning:

- [Fine-tuning LLMs on CSC supercomputers](fine-tuning.md)
- [Quantization in LLMs](quantization.md)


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
  
- [**LLM batch processing on supercomputers,**](inference.md) Roihu or
  LUMI. By running your own LLM on a supercomputer you have more
  control over what models to use, however more technical skills are
  required. This approach is intended for batch processing and not for
  running an interactive chat service.
  
The following subsections may be relevant for inference tasks:

- [LLM batch processing on supercomputers](inference.md)
- [Quantization in LLMs](quantization.md)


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

[RAG]: https://en.wikipedia.org/wiki/Retrieval-augmented_generation
[RAG-60K]: https://github.com/CSCfi/RAG-60K/tree/main
[Aitta]: https://aitta.csc.fi/public
[Aitta-docs]: https://docs.lumi-supercomputer.eu/laif/inference/aitta/
