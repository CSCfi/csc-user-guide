# Whisper – Different Model Sizes

These instructions are intended to help users select an appropriate Whisper model for different transcription tasks. The recommendations consider factors such as transcription quality, computational requirements, processing speed, and the suitability of the transcription output for different purposes.

## Choosing a Whisper Model

Whisper is available in several model sizes: Tiny, Base, Small, Medium, Large-v2 and Large-v3. Some Whisper implementations may also provide Turbo, a speed-optimized variant of Large-v3. These models differ in their computational requirements, processing speed and transcription performance. In general, smaller models require fewer resources and process recordings more quickly, while larger models typically provide higher transcription accuracy. Whisper's model families differ substantially in size, ranging from Tiny (39 million parameters) to Large-v3 (approximately 1.55 billion parameters). These differences affect both resource requirements and transcription output quality.

??? info "Why should you take model size into consideration? (click to reveal content)"
    Model selection affects more than transcription accuracy alone. Different Whisper models can produce noticeably different transcripts from the same recording. Smaller models are generally more prone to recognition errors, whereas larger models tend to generate more readable and standardized output. Linguistic evaluation of Whisper transcription output has shown that larger models may also omit repetitions, hesitations, filler words and other features characteristic of spoken language. As a result, the most accurate transcript is not always the most suitable transcript for a given task.
  
    The most suitable model depends on the intended use of the transcript. A model that performs well for captioning, accessibility purposes or meeting notes may not be the best choice for linguistic research, where preserving features of spoken language may be important. Similarly, a model that provides the highest transcription quality may require substantially more computational resources than a smaller model.
  
    This guide introduces the characteristics of each Whisper model size and provides recommendations for selecting a model based on different use cases. The recommendations are based on OpenAI's Whisper documentation, previous research, and linguistic evaluation of Whisper transcription output conducted in CSC's operating environment as part of a master's thesis.

## Quick model comparison

| Model | Speed | Resource requirements | Accuracy | Spoken language preservation | Best suited for | Suitable environment/s |
|---------|---------|---------|---------|---------|---------|---------|
| Tiny | Very high | Very low | Lower side | High | Testing, tasks requiring linguistic analysis |SD Desktop, LUMI, local installation, Hugging Face. |
| Base | High | Low | Lower side | High | Light transcription, linguistic analysis | SD Desktop, LUMI, local installation, Hugging Face. |
| Small | Moderate | Low–Moderate | Medium | High | General-purpose transcription, exploratory research | SD Desktop, LUMI, local installation, Hugging Face. |
| Medium | Moderate | Moderate | Medium | Moderate | Tasks requiring balancing accuracy and preservation of spoken-language features | SD Desktop, LUMI, local installation, Hugging Face. |
| Large-v2 | Lower | High | High | Moderate to low | Captions, accessibility materials, publication-ready transcripts, reducing post-editing | SD Desktop, LUMI, local installation, Hugging Face. |
| Large-v3 | Lower | Very high | Highest | Low | Highly readable transcripts, captions, meeting minutes, accessibility materials, public-facing transcripts | Aitta, SD Desktop, LUMI, local installation, Hugging Face. |
| Turbo | High | Moderate-high | High | Low | Large-scale transcription, automated workflows, situations where processing speed is important | SD Desktop, LUMI, local installation, Hugging Face. |

See ([**Instructions on using Whisper in different environments**](whisper_in_different_environments.md)).

## Tiny

??? default "(click to reveal content)"

    Tiny is the smallest Whisper model and has the lowest computational requirements. It is suitable for situations where processing speed is prioritized over transcription quality, such as testing workflows, processing large numbers of recordings, or creating draft transcriptions. 

    ### Characteristics

    - Lowest computational requirements of all Whisper models.
    - Fastest processing speed.
    - Suitable for quick testing and experimentation.
    - Produces a transcript that generally retains many features of spoken language.
    - Does not "clean" the transcription by removing repetitions etc.

    ### Be aware that

    - The Tiny model produces on average more errors than the larger model sizes.
    - The Tiny model introduces hallucinations, as in words that were not present in the original recording, slightly more than larger model sizes.
    - Lexical errors are particularly common with the Tiny model. These errors occur when a word is incorrectly recognized as another word.
    - Speech that contains hesitations, unclear pronunciation, dialects, or spontaneous conversation may be transcribed inaccurately.
    - More manual review and correction may be required than with larger models.
    - Although Tiny produces more recognition-related errors, it tends to preserve repetitions, hesitations and other spoken-language features more often than the larger models.
    - Transcripts generated using Tiny may require substantial manual correction before being used for publication, captioning or detailed analysis.

    ### Possible use cases

    Tiny works well when:

    - You want to test Whisper before processing a larger dataset.
    - You need a quick draft transcript.
    - Processing speed is more important than transcription quality.
    - The audio does not need to be cleaned by the tool.
    - The transcript will be reviewed and corrected manually before use.

## Base

??? default "(click to reveal content)"

    Base is the second-smallest Whisper model. It is designed to provide a balance between the speed of Tiny and the improved transcription quality offered by larger models. Base requires relatively little computational power and is suitable for users who need a lightweight model for general transcription tasks. 

    ### Characteristics

    - Low computational requirements.
    - Fast processing speed.
    - Requires slightly more resources than Tiny but fewer than Small, Medium and Large models.
    - Generally produces slightly more reliable transcription output than Tiny.
    - Provides a balance between speed and transcription quality.
    - Suitable for general-purpose transcription and everyday use.
    - Occupies a middle ground between the smallest and larger Whisper models.
    
    ### Be aware that
    
    - The difference in transcription quality between Tiny and Base may not always be noticeable, particularly in high-quality recordings.
    - Recognition errors may still occur, especially in recordings containing background noise, overlapping speech or unclear audio.
    - Manual review and correction may be required before the transcript is used for publication, accessibility purposes or detailed analysis.
    - Base does not offer the same level of transcription quality as the larger Whisper models.
    - Like other smaller Whisper models, Base may produce transcripts that remain relatively close to the original speech, but the extent to which spoken-language features are preserved depends on the recording and transcription task.
    
    ### Possible use cases
    
    Base works well when:
    
    - Computational resources are limited, but you would like somewhat more reliable transcription output than Tiny may provide.
    - You need a lightweight model that provides a balance between processing speed and transcription quality.
    - The transcript will be reviewed and edited before it is used.
    - You are creating draft transcripts of meetings, lectures or interviews that will be manually corrected later.
    - You are processing large numbers of recordings and need a compromise between speed and transcription quality.
    - You are testing Whisper on a representative sample of data before selecting a model for a larger project.
    - You are experimenting with speech-to-text tools and learning different transcription workflows.
    - You are producing working transcripts, notes or reference materials that do not require the highest possible transcription accuracy.

## Small

??? default "(click to reveal content)"

    Small is designed to provide a balance between processing speed and transcription quality. Compared to Tiny and Base, it generally produces more accurate transcripts while still maintaining relatively modest computational requirements. Within the Whisper model family, Small is often considered a practical choice for everyday transcription tasks where both efficiency and output quality are important. 
    
    ### Characteristics
    
    - Requires more computational resources than Tiny and Base, but substantially fewer than Medium and Large models.
    - Produces fewer incorrect word substitutions than Tiny and Base, resulting in more reliable transcription of spoken content.
    - Less likely than Tiny and Base to introduce words or phrases that were not present in the original recording.
    - Better suited for recordings containing multiple speakers, spontaneous conversation or moderate background noise than the smallest Whisper models.
    - Generally produces transcripts that are more faithful to the original recording than Tiny and Base while maintaining relatively fast processing speeds.
    - Represents a middle ground between speed-focused models and accuracy-focused models.
    - May preserve spoken-language features such as hesitations, repetitions and filler words more often than the largest Whisper models.
    
    ### Be aware that
    
    - The Small model still produces recognition errors and should not be considered equivalent to the larger Whisper models in transcription quality.
    - Challenging recordings containing background noise, overlapping speakers or unclear speech may still require substantial manual correction.
    - While less prone to incorrect word substitutions than Tiny and Base, the transcript may still contain incorrectly recognized words and phrases.
    - Transcription mistakes are still common enough that generated transcripts should be reviewed before publication or detailed analysis.
    - The transcription output may vary depending on recording quality, speech style and language.
    - Small provides a compromise between speed and quality.
    - Users seeking a highly readable transcript may prefer larger models, while users seeking a more faithful representation of spoken language may find Small a suitable compromise.
    
    ### Possible use cases
    
    Small works well when:
    
    - You need a balance between transcription quality and processing speed.
    - You are processing a moderate number of recordings.
    - The transcript will be reviewed and corrected before use.
    - You want better recognition accuracy than Tiny or Base without substantially increasing computational requirements.
    - You want a transcript that remains relatively close to the original speech while reducing the number of recognition errors typically associated with the smallest models.
    - You are producing working transcripts, meeting notes or draft captions that can be reviewed before publication.
    - You are conducting exploratory research or qualitative analysis where both transcription quality and preservation of spoken-language features are important.

## Medium

??? default "(click to reveal content)"

    Medium is designed for users who want to balance transcription quality over processing speed. It generally produces more accurate transcripts than Tiny, Base and Small, while requiring more computational resources. Medium often represents a balance between transcription accuracy and preservation of spoken-language features, making it suitable for many research and analysis workflows. 
    
    ### Characteristics
    
    - Higher transcription accuracy than Tiny, Base and Small.
    - Better at recognising words and spoken content than the smaller models.
    - Less likely to substitute words or introduce content that was not present in the original recording.
    - Produces a more consistent transcription output than smaller models.
    - Requires more computational resources than Tiny, Base and Small.
    - Marks a shift from primarily recognition-related errors towards omission-related errors.
    - Begins to streamline spoken language more noticeably than the smaller Whisper models.
    
    ### Be aware that
    
    - Medium may omit repetitions, hesitations, filler words and other features characteristic of spontaneous speech.
    - Omissions become a more significant source of error than in smaller models.
    - The model may remove words or expressions that do not contribute substantially to the apparent meaning of an utterance.
    - Spoken language may be represented in a cleaner and more standardized form than it appears in the original recording.
    - While generally more accurate than smaller models, the resulting transcript is not necessarily fully verbatim.
    - If preserving every feature of the spoken interaction is important, remember to check the transcript against the original recording.
    
    ### Possible use cases
    
    Medium works well when:
    
    - You need a balance between transcription accuracy and preservation of spoken language features.
    - You are transcribing research interviews, focus groups, or other conversational recordings.
    - You are conducting qualitative research, thematic analysis, or content analysis.
    - You need a transcript that is generally faithful to the original recording while reducing the recognition errors associated with smaller models.
    - You are creating transcripts for research purposes where both readability and representation of spoken language are important.
    - You want a transcript that remains relatively close to the original speech without the higher rate of recognition errors associated with Tiny and Base.
    - You are willing to review the transcript to verify that important spoken-language features have been preserved.

## Large-v2

??? default "(click to reveal content)"

    Large-v2 is a high-performance Whisper model designed for tasks where transcription quality is prioritized over processing speed. Compared to smaller Whisper models, it is better able to recognize spoken content accurately and generally produces transcripts that require less manual correction. Large-v2 is suitable for demanding transcription tasks where reliability and readability are important.
    
    ### Characteristics
    
    - High computational requirements.
    - Produces highly accurate transcription output.
    - Less prone to incorrect word substitutions than smaller Whisper models.
    - Better able to handle recordings containing multiple speakers, complex vocabulary or challenging audio conditions.
    - Produces readable and well-structured transcripts that often require less post-editing.
    - Prioritises transcription quality over processing speed.
    - Part of Whisper's largest model family and designed for tasks where accuracy is a primary consideration.
    
    ### Be aware that
    
    - Large-v2 requires more computational resources than Tiny, Base, Small and Medium.
    - Processing times are typically longer than with smaller models.
    - Larger Whisper models tend to favor readability and coherence over preserving every feature of the original speech.
    - Repetitions, hesitations, filler words and other spoken-language features may be omitted from the transcript.
    - The resulting transcript may be more streamlined and standardized than the original recording.
    - While this often improves readability, it may make the transcript less suitable for applications where a highly verbatim representation of speech is required.
    - If preserving spoken-language features is important, it may be useful to compare the output with that of a smaller model.
    
    ### Possible use cases
    
    Large-v2 works well when:
    
    - You need highly accurate transcripts of interviews, meetings, lectures or presentations.
    - You need materials that should require minimal manual correction.
    - You are producing transcripts that will be shared, published or used by a wider audience.
    - You are working with recordings that contain multiple speakers or specialized terminology.
    - You need a readable transcript that can be used with limited post-editing.
    - You are prioritizing transcription quality over processing speed and computational efficiency.

## Large-v3

??? default "(click to reveal content)"

    Large-v3 is the most advanced model in the Whisper model family. It is designed for users who prioritize transcription quality and are willing to use additional computational resources to achieve it. Compared to smaller Whisper models, Large-v3 is generally better at recognising spoken content accurately and consistently, resulting in transcripts that often require less manual correction. It is particularly well suited for tasks where readability and overall transcription quality are the primary priorities. 
    
    ### Characteristics
    
    - High computational requirements.
    - Produces very accurate transcription output.
    - Achieves lower overall error rates among the Whisper models.
    - Produces fewer lexical and phonological errors than smaller models.
    - Does not add additional words to the transcription output as much as the smaller models.
    - Shows strong performance in recognising spoken words and reducing recognition-related errors.
    - Produces clear, readable transcripts that often require less post-editing than smaller models.
    - Well suited for demanding transcription tasks where overall transcription quality is prioritised.
    
    ### Be aware that
    
    - Large-v3 does not simply reduce errors; it also changes how spoken language is represented in the transcript.
    - Larger Whisper models frequently omit repetitions, hesitations, filler expressions and other features characteristic of spoken interaction.
    - The resulting transcript may be more streamlined, standardised and written-language-like than the original recording.
    - While recognition accuracy is high, omission errors remain one of the most prominent error types.
    - The most readable transcript is not necessarily the most verbatim transcript.
    - If the goal is to analyze features of spoken language, such as hesitations, repetitions or interactional detail, a comparison with outputs from smaller models may be beneficial.
    - Larger Whisper models have been shown to prioritize coherent textual output over fully verbatim representation of speech.
    
    ### Possible use cases
    
    Large-v3 works well when:
    
    - You are creating captions for published video content and want to minimize manual correction.
    - You are producing accessibility materials that should be easy to read and understand.
    - You are creating transcripts for public distribution rather than detailed linguistic analysis.
    - You are generating meeting minutes from spoken discussions where readability is more important than preserving every hesitation, repetition or false start.
    - You are transcribing webinars, presentations or training materials that will be shared with a broad audience.
    - You are creating documentation from recorded discussions and want a transcript that resembles written language.
    - You are processing large collections of recordings and want to reduce the amount of post-editing required.
    - You are using transcripts as a basis for summarization, information extraction or other downstream AI-assisted workflows where transcription accuracy and readability are important.
    - You prioritize readability and overall transcription quality over preserving every detail of how something was originally spoken.

## Turbo

??? default "(click to reveal content)"

    Turbo is a speed-optimized variant of the Large-v3 model family. It is designed for users who want many of the benefits of a large Whisper model while reducing processing time and computational requirements. Turbo is primarily intended for efficiency rather than maximum transcription quality and may therefore represent a compromise between speed and accuracy. 
    
    ### Characteristics
    
    - Faster processing than Large-v2 and Large-v3.
    - Designed for efficient large-scale transcription workflows.
    - Particularly suited for situations where processing time is an important consideration.
    
    ### Be aware that
    
    - Turbo is optimized for speed rather than maximum transcription quality.
    - When transcription quality is the primary concern, Large-v2 or Large-v3 may be the preferred option.
    - Users should not assume that Turbo produces identical output to Large-v3.
    - Depending on the recording, Turbo may produce more recognition errors than the large Whisper models.
    - As a member of the Large model family, Turbo is likely to streamline spoken language by omitting repetitions, hesitations, filler words and other features characteristic of spontaneous speech.
    - The resulting transcript may be more standardized than the original recording.
    - Users should evaluate Turbo on a representative sample of their data before using it in larger projects.
    
    ### Possible use cases
    
    Turbo works well when:
    
    - You need to transcribe large numbers of recordings within a limited timeframe.
    - Processing speed is a higher priority than achieving the highest possible transcription quality.
    - You are building automated transcription pipelines that process recordings continuously or in batches.
    - You are creating large volumes of captions or transcripts where a small reduction in transcription quality is acceptable.
    - You are using transcripts as input for downstream tasks such as summarization, content indexing or information extraction.
    - You want a compromise between the quality of the large Whisper models and the efficiency of smaller models.

## Conclusions

There is no single Whisper model that is best for all kinds of transcription tasks. The most suitable model depends on the intended use of the transcript, available computational resources, processing time requirements, and the desired balance between transcription accuracy and representation of spoken language.

As model size increases, transcription quality generally improves, and recognition-related errors become less common. At the same time, larger models generally prioritize readability and coherent textual output, which may result in the omission of repetitions, hesitations, filler words and other features characteristic of spontaneous speech. As a result, the most accurate transcript is not always the most verbatim representation of the original recording.

When selecting a Whisper model:

- Choose Tiny or Base when processing speed, low computational requirements, or preservation of spoken-language features are important.
- Choose Small when you need a balance between speed, transcription quality and preservation of spoken-language characteristics.
- Choose Medium when you need a compromise between transcription accuracy and a relatively verbatim representation of speech.
- Choose Large-v2 or Large-v3 when transcription quality, readability and reduced post-editing effort are the primary goals.
- Choose Turbo when large volumes of recordings must be processed efficiently, and a small reduction in transcription quality is acceptable.

Regardless of the selected model, it is recommended to test the model on a representative sample of your own data before processing larger datasets. Audio quality, recording conditions, language, speaking style and subject matter can all affect the quality and characteristics of the generated transcript. Reviewing a sample of output before starting a larger project can help identify the most suitable model and reduce the need for reprocessing later. 

When possible, use the same model throughout the project. Different model sizes may produce noticeably different transcription outputs from the same recording, and changing models during a project may affect the consistency and comparability of the resulting transcripts. 

Ultimately, model selection should be driven by the purpose of the transcript. Users creating captions, accessibility materials, meeting minutes or other end-user-facing material may benefit from the readability offered by the larger models. Users conducting linguistic research or requiring more verbatim representations of speech may find that Medium, Small, Base or Tiny provide a more suitable balance between preserving spoken language features and transcription quality. 
