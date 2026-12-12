
import speech_recognition as sr
import sounddevice as sd
import pyttsx3
import webbrowser
import datetime

from gtts import gTTS
import streamlit as st
import tempfile

def speak(text):
    tts = gTTS(text=text, lang="en")

    with tempfile.NamedTemporaryFile(
        delete=False, suffix=".mp3"
    ) as audio_file:
        tts.save(audio_file.name)
        st.audio(audio_file.name, format="audio/mp3")

recognizer = sr.Recognizer()


def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()


def listen():
    print("\nListening... Speak now!")

    try:
        sample_rate = 16000

        data = sd.rec(
            5 * sample_rate,
            samplerate=sample_rate,
            channels=1,
            dtype="int16"
        )

        sd.wait()

        audio = sr.AudioData(
            data.flatten().tobytes(),
            sample_rate,
            2
        )

        command = recognizer.recognize_google(audio)

        print("You:", command)

        return command.lower().strip()

    except sr.UnknownValueError:
        speak("Please speak again.")
        return ""

    except sr.RequestError:
        speak("Internet connection problem.")
        return ""

    except Exception as e:
        print("Error:", e)
        return ""


# Start Assistant
speak("Hello! Your voice assistant is ready.")

while True:

    command = listen()

    if not command:
        continue

    if "youtube" in command:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")

    elif "google" in command:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")

    elif "date" in command:
        today = datetime.datetime.now().strftime("%D %B %Y")
        speak("Today's date is " + today)

    elif "time" in command:
        current_time = datetime.datetime.now().strftime("%I:%M %p")
        speak("Current time is " + current_time)

    elif "hello" in command:
        speak("Hello! How are you?")

    elif "stop" in command or "exit" in command:
        speak("Goodbye!")
        break

    else:
        speak("Sorry, I don't know that command.")



