#!pip install SpeechRecognition  # remove comment to install in case you get an error
# Download a sample WAV file from: https://www.kaggle.com/datasets/pavanelisetty/sample-audio-files-for-speech-recognition
# Upload it in Colab: open the Files panel (folder icon on the left) and upload into the /content/sample_data folder
# When asked for the filename, type the full path, for example: /content/sample_data/your_file.wav
import speech_recognition as sr  # External speech recognition library
recognizer = sr.Recognizer()  # Create a recognizer object
audio_file = input("Enter uploaded WAV filename: ")  # Type the exact uploaded filename
with sr.AudioFile(audio_file) as source:  # Open the audio file
    audio_data = recognizer.record(source)  # Read the audio data
transcript = recognizer.recognize_google(audio_data)  # Send audio for online transcription
print("Transcript:", transcript)  # Display recognized text
