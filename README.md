# 06 · Speech to Text

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/srinipusuluri/ai-python-06-speech-to-text/blob/main/notebook.ipynb)

Convert an uploaded speech recording into written words using speech recognition.

Part of the **AI Python Projects - Basics** series (6 of 25).
Live portal: https://srinipusuluri.github.io/ai-python-projects-basics/

| | |
|---|---|
| **Student input** | An uploaded WAV audio file. |
| **Program output** | Recognized words displayed as text. |
| **Libraries** | SpeechRecognition |

## What you will learn
- Understand audio files as program input.
- Use an imported speech-recognition library.
- Handle a transcription result and possible errors.

## Run it locally
```bash
pip install -r requirements.txt
python main.py
```

## Run it in Google Colab
Click the badge above - the notebook opens ready to run.

## Hint
SpeechRecognition is an external library. In Google Colab, remove the # before !pip install SpeechRecognition and run that install line once before running the program. Then upload a WAV audio file. recognize_google() performs the online transcription; microphone recording is not used in this basic version.
