import os
import webbrowser
import datetime

def speak(text):
    os.system(f'powershell -Command "Add-Type –AssemblyName System.Speech; '
              f'(New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\');"')

def assistant():
    print("AI Assistant Started...")
    speak("Hello, I am your AI assistant")

    while True:
        command = input("Enter Command: ").lower()

        if "youtube" in command:
            speak("Opening YouTube")
            webbrowser.open("https://www.youtube.com")

        elif "google" in command:
            speak("Opening Google")
            webbrowser.open("https://www.google.com")

        elif "time" in command:
            time = datetime.datetime.now().strftime("%H:%M:%S")
            speak(f"Current time is {time}")
            print("Current Time:", time)

        elif "exit" in command:
            speak("Goodbye")
            break

assistant()