# Whisper – Instructions for different environments

Whisper is a general-purpose speech recognition model that can be used for transcription, captioning, and speech analysis. The way Whisper is used can vary depending on the user's technical expertise, available time, and the size of the dataset.

This guide presents five environments:

- [Environment 1: Platform-based use through Hugging Face](#level1)
- [Environment 2: Use in CSC's AI Inference platform AITTA](#level2) 
- [Environment 3: Running Whisper locally](#level3)
- [Environment 4: Advanced use in CSC computing environment](#level4)
- [Environment 5: Whisper on Sensitive Data Desktop (SD Desktop)](#level5)

## Choosing an environment for Whisper

Whisper can be used through a variety of platforms and environments. The most suitable option depends on factors such as the size of the dataset, the level of control required, available computational resources, data sensitivity, and the user's technical expertise.

Some environments prioritize ease of use, while others provide greater flexibility and support for advanced workflows. In general, more technical environments provide more control over model selection, transcription parameters, and output formats, but may require additional technical knowledge.


The table below summarizes the intended use for each environment:

| Environment | Intended use |
|---|---|
| Environment 1 (External platforms i.e. Hugging Face) | More control over model selection and transcription settings without requiring command-line skills. |
| Environment 2 (AITTA) | Access to Whisper through CSC's AI Inference platform. |
| Environment 3 (Local Installation) | Running Whisper directly on your own computer. |
| Environment 4 (CSC's supercomputer LUMI) | Large-scale processing, research workflows, and reproducible transcription pipelines. |
| Environment 5 (Sensitive Data Desktop) | Processing sensitive and confidential data in a secure environment. |

## Which environment should you choose?

**Choose environment 1 (Hugging Face) if:**

- You want to experiment with different Whisper model sizes.
- You want access to additional features such as translation or timestamps.
- You do not want to use command-line tools.

**Choose environment 2 (AITTA) if:**

- You want to use Whisper through CSC's AI services.
- You are processing more than a few individual files.

**Choose environment 3 (Local Installation) if:**

- You want to run Whisper on your own computer.
- You have a frequent need to use Whisper and want direct access to the software.
- Your computer has sufficient processing power for the selected model.

**Choose environment 4 (CSC's supercomputer LUMI) if:**

- You are working with large datasets.
- You need reproducible research workflows.
- You want complete control over model selection, parameters and output formats.
- You need to automate transcription of multiple files.

**Choose environment 5 (Sensitive Data Desktop) if:**

- The recording contains sensitive, confidential, or restricted data.
- Data protection requirements prevent the use of external services.
- You need a secure environment for transcription work.

---

## <a id="level1"></a> Environment 1 – Using Whisper through external platforms (e.g. Hugging Face)

??? default "(click to reveal content)"

    **This environment is suitable when:**
    
    - You want more control over Whisper settings and model selection.
    - You do not want to use command-line tools.
    - You would prefer working with a smaller model size or with a wider selection of model sizes. See [instructions on choosing a model size](whisper_model_size_selection.md).
    - You are working with a small to moderate number of recordings.
    - The data can be processed in accordance with the platform's terms of service and data protection requirements.
    - You want translations in addition to transcriptions.
    
    ### What is Hugging Face?
    
    Hugging Face is a platform that hosts open-source artificial intelligence models and applications. It provides access to a large collection of machine learning models, including OpenAI's Whisper speech recognition models.
    
    Many Whisper implementations on Hugging Face can be used directly from a web browser without installing any software. Depending on the application, users may be able to upload audio files, select model settings, and download transcription results.
    
    ### Prerequisites
    
    - Ensure that your data can be processed using an external service.
    - Prepare your audio or video file in a supported format.
    
    ### Note that
    
    - Most spaces will only allow you to upload one audio file at a time
    - Some spaces will only allow you to set the model size and language after you have loaded the audio file!
    - Different spaces have different options. Some may include translations or timestamps while others do not. If you are looking for a specific feature, try searching for it in the Hugging Face Whisper spaces.
    - Processing speed also varies with different spaces (and the length of your audio file), but should not be more than a few minutes
      - Larger models generally require more processing time than smaller models.
    - Hugging Face is continuously updated, and particular spaces may change or be deleted occasionally
    
    ### Accessing Whisper through Hugging Face
    
    1. Go to [Hugging Face website.](https://huggingface.co/?utm_source=chatgpt.com)
    2. From the upper menu, choose **spaces.**    
    3. Then, search "Whisper" from the search bar "filter by name". Alternatively, search for a particular model in addition to Whisper, e.g. by typing "Whisper large-v2".
       - See [HERE](whisper_model_size_selection.md) for instructions on how to choose a model size.
    4. Several Whisper applications are available. Choose one that: is marked as *Running* and allows you to upload audio files.
    
    For example, [Whisper Web](https://huggingface.co/spaces/Xenova/whisper-web) and [Whisper Timestamped](https://huggingface.co/spaces/Xenova/whisper-word-level-timestamps) are currently available, working spaces for audio files. 
    
    ### How to use Whisper in Hugging Face
    
    #### Example: Using Whisper Web
    
    - Once you have opened [Whisper Web](https://huggingface.co/spaces/Xenova/whisper-web), load the desired audio file. You can decide whether you want to paste a link, choose a file from your computer or record audio immediately.
    - Once you have uploaded the audio, you will be able to change the settings. Open the settings from the "settings" icon in the right lower corner. 
    - From the window that opened, you can choose the model size, the source language and the task to perform. 
    - As for model size, you can select between the standard tiny and base models. If you check the box "Quantized", additional model sizes will become available.
        - Quantized models are compressed versions of the original Whisper models that require less memory and generally run faster in a web browser. Their transcription accuracy is usually very similar to that of the standard models, although a slight reduction in accuracy may occur in some cases.
    - If you check the "Multilingual" box, you will be offered additional choices to select the source language and to select the task to perform.
        - If you set the task as "transcribe", set the source language as the language used in the audio file.
        - If you set the task as "translate (to English)" (English is the only option), set the source language as the language used in the audio file (not English).
    - After setting the desired settings, close the settings window and click "Transcribe audio".
    - After the output is finished loading, you can choose to copy it straight from the Hugging Face page, or download is either as a .txt file or as a JSON transcript.
    
    #### Example: Using Whisper Timestamped
    
    - Once you have opened [Whisper Timestamped](https://huggingface.co/spaces/Xenova/whisper-word-level-timestamps), load the desired audio file.
        - Whisper Timestamped allows you to select a file from your computer or try out an example audio file to transcribe.
    - Once you have uploaded the audio file, you can set the language of the transcriptions from the lower right corner.
    - After choosing the language, press "Run model".
        - Whisper Timestamped does not have any additional setting options.
    - After the model is finished running, the transcript will appear underneath the audio file. You can either copy the text from there or download the transcript.
        - The only file offered for download is JSON.
        - Besides the name "Whisper Timestamped", only the JSON file download offers timestamps, unlike the text that appears under the audio file.
    
    ### Things to keep in mind
    
    **Features vary between Spaces:**
    
    - Different Spaces provide different functionality.
    - Some Spaces support only certain model sizes.
    - Some offer translation in addition to transcription.
    - Some include timestamps.
    - Output formats vary between Spaces.
    - Some settings may only become available after uploading an audio file.
    
    **Speed and availability:**
    
    - Most Spaces process one audio file at a time.
    - Processing a large quantity of files through web-based platforms like Hugging Face might be slow compared to high-performance computing options.
    - Processing times vary depending on the selected model, audio length, and current system load.
    - Larger models generally require more processing time than smaller models.
    - Hugging Face is continuously updated, and individual Spaces may change or become unavailable over time.
    
    ### Good practices
    
    - Review a sample of transcripts before processing all recordings.
    - Go over the transcriptions for possible issues and mistakes made by Whisper.
    - Anonymize the audio and/or transcriptions if necessary
    - Use the same model throughout a project whenever possible.
    - Document the model, space, and settings used.
    - If the transcription is used for linguistic research, evaluate whether the chosen model preserves the level of detail required for analysis.

---

## <a id="level2"></a>  Environment 2 – Whisper through LUMI AI Factory's AI Inference platform Aitta

??? default "(click to reveal content)"

    **This environment is suitable when:**
    
    - You want to use Whisper without installing the software or managing computing resources.
    - You want to access Whisper through CSC's AI inference service.
    - You want to test speech recognition through a web interface.
    - You want to develop applications or automated workflows that use speech recognition.
    - You want to process audio recordings programmatically through an API.
    
    ### What is Aitta?
    
    Aitta is the LUMI AI Factory's inference service, designed for testing and developing applications and workflows that require AI inference. It allows users to interact with open-weight AI models running on LUMI's hardware without managing software installations, GPU resources or batch jobs.
    
    For speech recognition, Aitta provides access to OpenAI's Whisper Large-v3 model. Because the model is hosted by Aitta, users can take advantage of LUMI's computational resources without needing direct access to GPUs or a local Whisper installation.
    
    If you require a different Whisper model size, a fine-tuned model or more control over the transcription workflow, you can run Whisper yourself on a suitable computing system, such as LUMI.
    
    ## There are two ways to use Aitta:
    
    - **Web interface:** For quick testing and transcribing individual recordings.
    - **OpenAI-compatible API:** For developing applications and automated transcription workflows.
    
    Aitta is intended for research and development. As the service relies on LUMI's computing resources, the availability of individual models is not guaranteed at all times.
    
    ### Prerequisites
    
    Before starting:
    
    - Ensure that you have a valid LUMI account.
    - Ensure that you have access to at least one active LUMI project.
    - Prepare an audio file for transcription.
    - If using the API, ensure that Python is installed on the computer where you intend to run your script.
    
    ### Note that
    
    - Aitta currently provides access only to Whisper Large-v3. Check the available models before starting, as availability may change.
    - Aitta manages the computing resources required to run Whisper, so you do not need a GPU on your own computer.
    - If the model is not currently running, you may need to wait for computing resources to become available.
    - The web interface is primarily intended for interactive testing and individual transcription requests.
    - The API allows you to automate transcription requests and integrate Whisper into other applications.
    - Audio files submitted through the API are limited to 25 MiB.
    - The web interface does not preserve its displayed history after you leave the page. Save any results you want to keep.
    
    ### Using Whisper through the Aitta web interface
    
    The easiest way to try speech recognition with Aitta is through the web interface.
    
    1. Open [AITTA](https://aitta.csc.fi/).
    2. Select "Log In".
    3. Authenticate using your CSC account, Haka or another supported authentication method.
    4. Select the appropriate LUMI project if prompted.
    5. Find the Whisper model among the available models.
    6. Select the model to open its interface.
    
    If the model is not currently running:
    
    1. Select "Start model".
    2. Wait for Aitta to allocate the necessary computing resources and load the model.
    3. Once the model is ready, the transcription interface becomes available.
    
    **To transcribe a recording:**
    
    1. Upload an audio file using the audio input option.
    2. Submit the recording for transcription.
    3. Wait for the transcription to complete.
    4. Review the generated transcript.
    5. Copy and save the transcript if you want to keep it.
    
    The generated transcript is displayed in the same view. The web interface does not provide persistent storage for the displayed history, so results should be saved before leaving the page.
    
    For processing larger numbers of files or workflows where transcription results need to be saved automatically, use the Aitta API instead.
    
    ### Using Whisper through the Aitta API
    
    The Aitta API allows you to access Whisper programmatically. This is useful when developing applications or creating automated transcription workflows.
    
    The API is OpenAI-compatible, meaning that the standard OpenAI Python library can be used to access it.
    
    Because the model runs on Aitta's infrastructure, your own code does not require a GPU and can run on your computer or another environment with Python installed.
    
    #### Getting an access token
    
    To use the API, you first need an access token.
    
    - Open the [AITTA website](https://aitta.csc.fi/).
    - Select "Generate token".
    - Authenticate if required.
    - Select the appropriate LUMI project.
    - Copy the generated access token.
    
    Alternatively, you can generate the token directly through <https://aitta-auth.csc.fi/myToken>.
    
    The token is used to authenticate requests sent to AITTA.
    
    Before running the script, save your access token as an environment variable named `AITTA_API_KEY`. See the [LUMI Documentation AITTA instructions](https://docs.lumi-supercomputer.eu/laif/inference/aitta/) for details.
    
    #### Installing the Python library
    
    The Aitta API can be accessed using the OpenAI Python library.
    
    Open a terminal application on the computer where you intend to run your transcription script.
    
    Install the library using the command:
    
    ```bash
    pip install openai
    ```
    
    Once the installation is complete, the library can be used to send transcription requests to Aitta.
    
    #### Running a transcription
    
    1. Create a folder on your computer for the transcription project.
    2. Place the audio file you want to transcribe inside the folder. For example, name it `recording.wav`.
    3. Open a text editor and create a Python file named `transcribe_aitta.py` in the same folder.
    4. Before running the script, save your access token as an environment variable named `AITTA_API_KEY`.
    5. Add the following code, replacing `<your token>` with your AITTA access token:
    
        ```python
        import os
        from openai import OpenAI
        
        client = OpenAI(
            api_key=os.environ["AITTA_API_KEY"],
            base_url="https://aitta-api.csc.fi/openai/v1"
        )
        
        with open("recording.wav", "rb") as audio:
            result = client.audio.transcriptions.create(
                model="openai/whisper-large-v3",
                file=audio
            )
        
        with open("transcription.txt", "w", encoding="utf-8") as output:
            output.write(result.text)
        
        print("Transcription saved as transcription.txt")
        ```
        
        In this example:
        
        - `AITTA_API_KEY` retrieves the access token from the environment variable.
        - `base_url` specifies the AITTA API endpoint.
        - `recording.wav` is the audio file to be transcribed.
        - `openai/whisper-large-v3` selects the Whisper model.
        - `transcription.txt` is the name of the generated transcription file.
    
    6. Save the Python script.
    7. Open a terminal in the folder containing the script and recording.
    8. Run the following command:
    
    ```bash
    python transcribe_aitta.py
    ```
    
    The script sends the recording to Aitta for transcription and saves the generated text as `transcription.txt`.
    
    The output file is saved in the current working directory, meaning the folder from which the script is executed.
    
    On some Linux and macOS systems, you may need to use `python3 transcribe_aitta.py` instead.
    
    If your audio file is stored elsewhere, specify its full file path in the script.
    
    ### Working with transcription output
    
    The way transcription results are accessed depends on whether you use the web interface or API.
    
    **Web interface:**
    
    - The generated transcript is displayed directly on the page.
    - You can copy the transcript and save it manually.
    - The displayed history may be lost when leaving the page or if the model becomes unavailable.
    
    **API:**
    
    - The transcription is returned to the Python script.
    - Results can be displayed, saved, or processed further.
    - Each recording is submitted as a separate transcription request.
    - The API supports JSON, text, and verbose JSON response formats.
    
    ### Good practices
    
    - Review generated transcripts before using them for research, publication, or captioning.
    - Check names, numbers, abbreviations and specialized terminology carefully.
    - Save transcription results after processing, especially when using the web interface.
    - Keep your API access token secure and revoke it immediately if it is accidentally exposed.
    - Document the model and settings used for transcription.
    - If processing multiple recordings, save each transcript separately.

---

## <a id="level3"></a>  Environment 3 – Running Whisper locally

??? default "(click to reveal content)"

    **This environment is suitable when:**
    
    - You want to run Whisper directly on your own computer.
    - You need more control over transcription settings and model selection than browser-based services provide.
    - You want to keep audio files on your own device.
    - You frequently use Whisper and would benefit from a reusable installation.
    - Your computer has sufficient processing power for the selected model.
    - You want access to all available Whisper model sizes.
    
    ### What does running Whisper locally mean?
    
    Running Whisper locally means installing the software directly on your own computer and performing transcription there instead of using an online service or remote computing environment.
    
    This approach provides direct control over model selection, transcription settings and output formats. Once installed, Whisper can be used without relying on external transcription services.
    
    The performance of a local installation depends on the available hardware. Smaller Whisper models can typically run on most modern computers, while larger models may require more powerful processors, graphics, cards, or memory.
    
    ### Prerequisites
    
    Before starting:
    
    - Ensure that Python is installed on your computer.
    - Ensure that you have sufficient disk space for Whisper models and transcription outputs.
    - Prepare audio or video files in a supported format (e.g. .wav, .mp3, .m4a, .flac or .ogg).
    - Verify that your computer meets the requirements of the selected model size.
    - Have basic familiarity with the command line.
    
    ### Note that
    
    - Processing speed depends entirely on the hardware of your computer.
    - Larger Whisper models require substantially more computational resources than smaller models.
    - The first time a model is used, Whisper automatically downloads it to your computer.
    - Local installations typically provide more flexibility than browser-based services but require more technical knowledge.
    - Depending on your operating system, additional software dependencies may be required before Whisper can be installed.
    
    ### Installing and running Whisper
    
    Before installing Whisper, create and activate a Python virtual environment. This keeps the Whisper installation separate from other Python packages on your computer.
    
    Open a terminal application (such as Command Prompt or PowerShell on Windows, Terminal on macOS, or Terminal on Linux).
    
    **Linux and macOS:**
    
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```
    
    **Windows (Command Prompt):**
    
    ```bat
    python -m venv .venv
    .venv\Scripts\activate.bat
    ```
    
    **Windows (PowerShell):**
    
    ```powershell
    python -m venv .venv
    .\.venv\Scripts\Activate.ps1
    ```
    
    Once the virtual environment has been activated, install Whisper using Python's package manager, pip:
    
    ```bash
    pip install openai-whisper
    ```
    
    ### Installing FFmpeg
    
    Some operating systems may also require FFmpeg, which Whisper uses to process audio and video files. If FFmpeg is not already installed on your computer, you will need to install it separately.
    
    For example, on Ubuntu or other Debian-based Linux distributions:
    
    ```bash
    sudo apt update
    sudo apt install ffmpeg
    ```
    
    For macOS, you can install FFmpeg using Homebrew:
    
    ```bash
    brew install ffmpeg
    ```
    
    If you cannot use Homebrew, for example because you do not have administrator rights, you can alternatively install the imageio-ffmpeg Python package:
    
    ```bash
    pip install imageio-ffmpeg
    ```
    
    However, this alternative may require additional configuration to make the FFmpeg executable accessible to Whisper. On macOS, run:
    
    ```bash
    export PATH="$(python -c 'import imageio_ffmpeg, os; print(os.path.dirname(imageio_ffmpeg.get_ffmpeg_exe()))'):$PATH"
    ```
    
    This adds the directory containing the FFmpeg executable to your terminal's PATH for the current session, allowing Whisper to locate it.
    
    On Windows, FFmpeg can be installed using a package manager such as Chocolatey or Scoop.
    
    If you have Chocolatey installed, open Command Prompt or PowerShell and run:
    
    ```bat
    choco install ffmpeg
    ```
    
    Alternatively, if you have Scoop installed, run:
    
    ```bat
    scoop install ffmpeg
    ```
    
    You only need to use one of these methods.
    
    After installation, close and reopen your terminal to ensure that FFmpeg is accessible. Then check the installation by running:
    
    ```bash
    ffmpeg -version
    ```
    
    If the command displays version information, FFmpeg is accessible from your terminal, and you can proceed with the transcription instructions.
    
    ### Running a transcription
    
    Before running Whisper, prepare an audio file containing speech. Whisper supports several common audio formats, including .mp3, .wav, .m4a, .flac and .ogg.
    
    For simplicity, place the audio file in the same folder from which you will run Whisper.
    
    Suppose the audio file is named:
    
    ```
    recording.wav
    ```
    
    Run Whisper using the following command:
    
    ```bash
    whisper recording.wav --model small --language en
    ```
    
    In this example:
    
    - `recording.wav` is the audio file to be transcribed.
    - `--model small` selects the Small Whisper model.
    - `--language en` specifies that the audio is in English.
    
    Additional options include:
    
    - `--model_dir` specifies where downloaded Whisper models are stored (default location is `~/.cache/whisper`).
    - `--output_dir` specifies where transcription outputs are saved.
    
    If not specified, Whisper uses default locations.
    
    If the audio file is stored elsewhere, specify the file path explicitly:
    
    ```bash
    whisper /home/user/recordings/recording.wav --model small --language en
    ```
    
    ### Working with output
    
    After the transcription is complete, Whisper generates output files containing the transcription in one or more formats.
    
    These may include:
    
    - Plain text transcripts (.txt)
    - Subtitle files (.srt)
    - Subtitle files (.vtt)
    - JSON files for further processing
    
    Unless another output location is specified, Whisper saves the generated files in the current working directory, meaning the folder from which the command is executed.
    
    ### Good practices
    
    - Review a sample of transcripts before processing all recordings.
    - Go over the transcriptions for possible issues and mistakes made by Whisper.
    - Use the same model throughout a project whenever possible.
    - Document the model and settings used.
    - If the transcription is used for linguistic research, evaluate whether the chosen model preserves the level of detail required for analysis.
    - Keep original recordings so that transcription results can be verified if necessary.
    - If you are processing large datasets, consider using CSC supercomputers instead.

---

## <a id="level4"></a>  Environment 4 – Advanced use in CSC supercomputing environment LUMI

??? default "(click to reveal content)"

    **This environment is suitable when:**
    
    - You are processing large datasets or many files.
    - You need reproducible workflows.
    - You want to choose the Whisper model yourself.
    - You need structured output for analysis (JSON).
    
    This environment uses ready-made scripts from the course repository [open-speech-model](https://github.com/mahnoormahnoorr/open-speech-model).
    
    ### Prerequisites
    
    - A LUMI account and a LUMI project with GPU resources.
    - An SSH key for logging in (see [Logging in to LUMI](https://docs.lumi-supercomputer.eu/firststeps/loggingin/)).
    - Basic familiarity with the Linux command line.
    - Audio or video files in a common format (e.g. .wav, .mp3, .m4a, .flac or .mp4).
    
    If you are new to LUMI, start with the [LUMI AI Factory onboarding materials](https://lumi-ai-factory.github.io/LUMI_AIF_Onboarding/#the-lumi-workflow).
    
    ### Note that
    
    - **Personal data:** Recordings of identifiable people are usually personal data. Before processing personal data on LUMI, you must agree to LUMI's data processing terms and complete a description of the processing (see [LUMI terms and policies](https://lumi-supercomputer.eu/termsandpolicies/)). For sensitive data, use environment 5.
    - **Output:** The scripts produce plain text and JSON. They do not produce subtitle files, speaker labels or translations.
    
    ### Setting up (once)
    
    In all commands, replace `project_xxx` with your LUMI project number.
    
    1. Log in to LUMI at [www.lumi.csc.fi](https://www.lumi.csc.fi/). On the front page, select "Login node shell". You can also find it in the "Tools" menu.
    
    2. Download the course repository to LUMI. It contains the ready-made scripts that run Whisper, including `transcribe.sh`, which you will use to transcribe your recordings. Execute these commands in the terminal:
    
        ```bash
        mkdir -p /scratch/project_xxx/$USER
        cd /scratch/project_xxx/$USER
        git clone https://github.com/mahnoormahnoorr/open-speech-model.git
        cd open-speech-model
        mkdir -p logs
        ```
        
        These commands:
        
        - Create a folder for you in your project's storage area and open it.
        - Download the repository into a new folder called `open-speech-model` and open that folder.
        - Create an empty folder called "logs" inside it.
        
        Each time you run a transcription, LUMI saves a log file in the logs folder. It is a text file that shows how the transcription went and any error messages. Do not skip creating this folder, because LUMI cannot save the log files without it.
    
    3. Open the software container. This is a ready-made package, provided on LUMI, that contains most of the software Whisper needs. Execute these commands in the terminal:
    
        ```bash
        module load Local-LAIF lumi-aif-singularity-bindings
        export SIF=/appl/local/laifs/containers/lumi-multitorch-u24r72f21m50t211-20260929_104918/lumi-multitorch-full-u24r72f21m50t211-20260929_104918.sif
        singularity shell "$SIF"
        ```
        
        These commands:
        
        - Prepare LUMI for using the container.
        - Tell LUMI which container to use.
        - Open the container.
    
    4. Install the Python packages that the transcription script uses. They are listed in the repository's `requirements.txt` file. The most important ones for transcription are:
    
        - Transformers, which downloads and runs the Whisper models.
        - Librosa and Soundfile, which read audio files.
        
        The file also contains packages for other scripts in the repository, such as those for evaluating models. They are installed at the same time.
        
        Execute these commands in the terminal, after the word `Apptainer>`:
        
        ```bash
        python -m venv venv --system-site-packages
        source venv/bin/activate
        export PYTHONPATH=$PWD/venv/lib/python3.12/site-packages:$PYTHONPATH
        pip install --upgrade pip "certifi>=2026.10.19"
        pip install --no-cache-dir -r requirements.txt
        exit
        ```
        
        These commands:
        
        - Create a folder called `venv`, where the packages are stored, and start using it.
        - Tell Python to use the packages in venv before the ones in the container.
        - Update pip, the tool that installs Python packages, and its security certificates.
        - Install the packages listed in `requirements.txt`.
        - Close the container.
    
        The installation can take a few minutes, and a lot of text appears while it runs. You may see a line starting with ERROR: pip's dependency resolver, followed by lines about packages such as vllm or sentence-transformers, and messages such as Can't uninstall 'transformers'. You can ignore these, because the transcription script does not use the packages with conflicts, and the correct versions are installed in your venv folder. The installation has succeeded if you see a line starting with Successfully installed near the end. When everything is finished, the last line starts with your username again.
    
    The setup is now complete, and you do not need to repeat it. The transcription script opens the container by itself.
    
    ### Uploading your recordings

    Before you upload, note that:
    
    - A single file can be up to 10 GB.
    - Every recording needs a different name, because the transcripts are named after the recordings. If a file with the same name is already in the folder, it is replaced without a warning.
    - File names should not contain spaces, because spaces cause problems in the commands. For example, use interview_1.mp3 instead of interview 1.mp3.
    
    If your recordings are in Allas, see [CSC's instructions for using Allas from LUMI](../../data/Allas/allas_lumi.md).

    1. Create a folder for the recordings you want to transcribe:

        ```bash
        mkdir -p /scratch/project_xxx/$USER/my_audio
        ```
    
    2. Upload your recordings in the LUMI web interface:
    
        - Go to the front page at www.lumi.csc.fi and open the "Files" menu at the top.
        - Select your project's scratch folder, /scratch/project_xxx.
        - Open the folder with your username, and then the folder my_audio.
        - Upload the recordings from your computer. You can drag them into the browser window or select them from your folders. Wait until the upload has finished before you close the browser tab.
    
    3. Check that the recordings are in the right place. Run this command in the terminal:
    
        ```bash
        ls /scratch/project_xxx/$USER/my_audio
        ```
    
        The names of your recordings should appear. If nothing appears, the files were uploaded to a different folder.
        
    
    ### Running a transcription
    
    Always submit jobs from the `open-speech-model` folder:
    
    ```bash
    cd /scratch/project_xxx/$USER/open-speech-model
    ```
    
    Try one recording first:
    
    ```bash
    sbatch --account=project_xxx whisper/transcribe.sh --audio /scratch/project_xxx/$USER/my_audio/recording.mp3 --language en
    ```
    
    When the result looks right, transcribe the whole folder:
    
    ```bash
    sbatch --account=project_xxx whisper/transcribe.sh --audio /scratch/project_xxx/$USER/my_audio/ --language en
    ```
    
    In this example:
    
    - `sbatch` sends the transcription to LUMI's queue as a job. It starts when a GPU becomes available, so it may not begin immediately.
    - `whisper/transcribe.sh` is the script from the course repository that runs Whisper.
    - `--account` is the project whose GPU resources are used.
    - `--audio` is a single recording or a folder. Subfolders are included.
    - `--language en` specifies that the audio is in English. Use `fi` for Finnish. If you leave this out, Whisper detects the language.
    
    ### Changing the Whisper model size
    
    The default model is Turbo (`openai/whisper-large-v3-turbo`). To use another model, add `--model` and the full model name:
    
    ```bash
    sbatch --account=project_xxx whisper/transcribe.sh --audio /scratch/project_xxx/$USER/my_audio/ --language en --model openai/whisper-medium
    ```
    
    | Model | Name to use with `--model` |
    |---|---|
    | Tiny | `openai/whisper-tiny` |
    | Base | `openai/whisper-base` |
    | Small | `openai/whisper-small` |
    | Medium | `openai/whisper-medium` |
    | Large-v2 | `openai/whisper-large-v2` |
    | Large-v3 | `openai/whisper-large-v3` |
    | Turbo (default) | `openai/whisper-large-v3-turbo` |
    
    Larger models generally make fewer errors, but they often leave out repetitions, hesitations and filler words. See [HERE](whisper_model_size_selection.md) for more guidance.
    
    ### Following the job
    
    When you submit a job, LUMI prints its job ID. Check your jobs with:
    
    ```bash
    squeue --me
    ```
    
    A finished job no longer appears in the list. To read its log, replace `12345` with your job ID:
    
    ```bash
    less logs/whisper-transcribe-12345.out
    ```
    
    The end of the log shows how many recordings were transcribed and how many failed. Press `q` to close the log.
    
    A job can run for one hour by default. For large datasets, set a longer limit, up to three days, by adding for example `--time=10:00:00` directly after `sbatch`. If a job runs out of time, submit it again. Recordings that already have a transcript are skipped.
    
    ### Working with output
    
    The transcripts are saved in /scratch/project_xxx/asr-data/transcripts/, in a folder named after the model, e.g. whisper-medium. The folder contains:
    
    - One .txt file per recording, with the transcript as plain text.
    - transcripts.jsonl, with all transcripts in JSON format, one recording per line. Each line also includes the file path, duration, model and language setting.
    
    To download the transcripts, use the LUMI web interface:
    
    - Go to the front page at www.lumi.csc.fi and open the "Files" menu at the top.
    - Select your project's scratch folder, /scratch/project_xxx.
    - Open the folder asr-data, then transcripts, and then the folder of the model you used, e.g. whisper-medium.
    - Select the files you need and download them to your computer.
    
    The transcripts folder is shared by everyone in your LUMI project. If someone has already transcribed a recording with the same file name and the same model, your recording is skipped. To avoid this, use file names that are unique within your project, for example by adding your initials.
    
    ### Good practices
    
    - Test the model on a small sample before processing all recordings.
    - Check the transcripts against parts of the original recordings.
    - Use the same model and settings throughout a project, and document them.
    - For linguistic research, check that the model preserves the spoken-language features you need.
    - Download your results and delete files you no longer need from LUMI.
    
    If a command does not work, check the [repository's README](https://github.com/mahnoormahnoorr/open-speech-model#readme) for changes.

---

## <a id="level5"></a> Environment 5 – Whisper on Sensitive Data Desktop

??? default "(click to reveal content)"

    **Tutorial:** For an exercise-based tutorial on Whisper in SD Desktop, see [this exercise](../../data/sensitive-data/tutorials/whisper-course.md).
    
    **This environment is suitable when:**
    
    - The audio files contain sensitive or confidential information.
    - The audio files contain personal data, healthcare data or other restricted information.
    - Data protection requirements prevent the use of public transcription services or standard computing environments.
    - You want to process audio files within CSC's secure sensitive data infrastructure.
    - Data security is a higher priority than processing speed or computational performance.
    
    ### What is Sensitive Data Desktop?
    
    Sensitive Data Desktop (SD Desktop) is a secure virtual desktop environment provided by CSC for storing and analyzing sensitive research data.
    
    Unlike other environments described in these instructions, SD Desktop is selected primarily because of data protection requirements rather than ease of use, computational performance, or scalability.
    
    SD Desktop can be accessed through a web browser, and it provides a secure environment for using Whisper with sensitive research data.
    
    ### Prerequisites
    
    - Ensure that you have a CSC use account.
    - Enable multi-factor authentication (MFA) for your CSC account.
    - Ensure that your CSC project has both SD Desktop and SD Connect enabled.
    - Prepare the audio files for upload.
    - Ensure that the material may be legally processed within the secure environment.
    
    ### Note that
    
    - Files must first be uploading Through SD Connect before they can be processed in SD Desktop.
    - SD Desktop is designed for secure processing rather than large-scale batch processing.
    - Security measures may make some workflows differ from those used on a standard desktop computer.
    - Whisper must be installed through the SD Software Installer before use.
    - Larger Whisper models generally require more processing time than smaller models.
    - Sensitive data should remain within the secure environment unless appropriate export procedures have been followed.
    
    ### Preparing data
    
    Before audio files can be processed in SD Desktop, they must be uploaded to SD Connect.
    
    SD Connect is a secure file-storage service that allows sensitive files to be transferred into CSC's sensitive data environment.
    
    Upload your audio or video file to the appropriate SD Connect project and folder using the SD Connect web interface.
    
    Once the upload is completed, the file will be available for import into SD Desktop.
    
    ### Accessing SD Desktop
    
    Open the SD Desktop service using your web browser and connect to your virtual desktop.
    
    After logging in:
    
    - Select the correct CSC project.
    - Open your virtual desktop.
    - Open the Data Gateway application.
    - Connect to the appropriate SD Connect project.
    - Import the required audio or video files from SD Connect into the desktop environment.
    
    The imported files are now available for transcription within SD Desktop.
    
    ### Installing Whisper
    
    Whisper can be installed through the SD Software Installer.
    
    After installation, Whisper becomes available as a command-line tool within SD Desktop. The version provided by CSC is based on Faster-Whisper-XXL.
    
    Open a terminal inside SD Desktop and navigate to the directory containing your audio file.
    
    To transcribe a recording:
    
    ```bash
    whisper recording.mp3 --model medium --threads 4
    ```
    
    In this command:
    
    - `recording.mp3` is the audio file to be transcribed.
    - `--model medium` selects the Medium Whisper model.
    - `--threads 4` allows Whisper to use four CPU threads during processing.
    
    You can also specify the language of the recording:
    
    ```bash
    whisper recording.mp3 --model large --language English --threads 4
    ```
    
    Specifying the language may improve processing speed and help prevent incorrect language detection.
    
    For recordings containing multiple speakers, Whisper may also support speaker diarization:
    
    ```bash
    whisper interview.mp4 --model large --diarize pyannote_v3.0 --num_speakers 2
    ```
    
    ### Working with output
    
    You can specify an output directory using the `-o` parameter:
    
    ```bash
    whisper recording.mp3 --model large --language English -o transcription_results
    ```
    
    Typical output files include:
    
    - Plain-text transcripts (.txt)
    - Caption files (.srt)
    - Web-compatible subtitle files (.vtt)
    - Structured transcription data (.json)
    
    Unless another location is specified, the generated files are saved within the SD Desktop environment.
    
    ### Good practices
    
    - Review the transcription before using it for research purposes.
    - Verify diarization results if speaker identification is important.
    - Use the same Whisper model throughout a project whenever possible.
    - Document the model and settings used.
    - Consider whether transcription accuracy, readability or preservation of spoken-language features is most important for your intended use case.
    - Follow CSC procedures when handling, storing, or exporting sensitive data.
    - Remember that SD Desktop is designed primarily for secure data processing rather than the large-scale transcription workflows better suited to CSC supercomputers.
