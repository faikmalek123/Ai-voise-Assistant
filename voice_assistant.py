
import speech_recognition as sr
import pyttsx3

# Text to Speech Engine
engine = pyttsx3.init()

def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

def listen():
    recognizer = sr.Recognizer()

    with sr.Microphone() as source:
        speak("Listening... Please speak.")
        recognizer.adjust_for_ambient_noise(source, duration=1)

        try:
            audio = recognizer.listen(source, timeout=5)
            text = recognizer.recognize_google(audio)

            print("You:", text)
            return text.lower()

        except sr.WaitTimeoutError:
            speak("No voice detected.")
            return ""

        except sr.UnknownValueError:
            speak("Sorry, I could not understand.")
            return ""

        except sr.RequestError:
            speak("Internet connection problem.")
            return ""

def main():
    speak("Hello! Welcome to Voice AI Assistant.")

    while True:
        command = listen()

        if "hello" in command:
            speak("Hello! How can I help you?")

        elif "your name" in command:
            speak("I am your Voice AI Assistant.")

        elif "stop" in command or "exit" in command:
            speak("Goodbye!")
            break

        elif command:
            speak("Sorry, I don't know that command.")

if __name__ == "__main__":
    main()
