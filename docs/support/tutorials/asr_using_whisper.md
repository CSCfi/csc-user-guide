# Automatic speech recognition using whisper

Shortcut to instructions on choosing a Whisper model size and for choosing an operating environment:

- [**Whisper model size selection**](whisper_model_size_selection.md)
- [**Whisper in different environments**](whisper_in_different_environments.md)


## Whisper and automatic speech recognition 

Automatic speech recognition (ASR) is a technology that converts spoken language into text. ASR can be used to create transcripts of interviews, meetings, lectures, podcasts and other recordings, making spoken content easier to analyse, search, share and reuse.

One of the most widely used open-source ASR tools is Whisper, a speech recognition model developed by OpenAI. Different Whisper models and deployment environments are suitable for different use cases, depending on factors such as the size of the dataset, available computing resources, data sensitivity and the desired type of transcription output. Currently, Whisper supports approximately 100 different languages.

See below for guides on model selection and choosing an environment. 

## Instructions for choosing a Whisper model

Whisper is available in several model sizes, including Tiny, Base, Small, Medium, Large-v2, Large-v3 and Turbo. These models differ in their computational requirements, processing speed, transcription quality and the way they represent spoken language in the generated transcript.

This guide helps you select the most appropriate model for your use case. It explains the characteristics of each model size and provides recommendations for tasks such as:

- Creating captions
- Preserving spoken language features
- Producing highly readable transcripts
- Large-scale transcription projects
- Lightweight or resource-constrained projects

The guide also discusses the trade-offs between transcription accuracy, readability and preservation of spoken-language characteristics.

Open the guide: [**Whisper model size selection**](whisper_model_size_selection.md)

## Instructions for using Whisper in different environments

Whisper can be used through several different platforms and services, ranging from browser-based tools to CSC supercomputers and secure environments for sensitive data.

This guide helps you choose the most suitable environment for your needs and provides instructions for using Whisper in:

- Video.CSC
- Hugging Face
- CSC's AI Inference platform AITTA
- Local installation
- LUMI supercomputer
- Sensitive Data Desktop

The guide is intended for users with varying levels of technical expertise, from beginners looking for a simple transcription solution to advanced users working with large datasets or sensitive research data.

Open the guide: [**Whisper in different environments**](whisper_in_different_environments.md)

## Not sure where to start?

- If you already know where you want to run Whisper but are unsure which model size to choose, start with the guide on choosing a Whisper model.
- If you are looking for the easiest way to transcribe a recording, start with the guide on using Whisper in different environments.
- If both the environment and model size are unfamiliar, it is recommended to first choose an environment and then select a model that suits your transcription goals. Note that not all model sizes are available in all environments. 
