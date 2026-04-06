import sounddevice as sd
import soundfile as sf
import speech_recognition as sr
import pyttsx3
import numpy as np
import webbrowser
import os
import google.generativeai as genai

# ================== GEMINI SETUP ==================
API_KEY = "PASTE_YOUR_API_KEY_HERE"
genai.configure(api_key=API_KEY)
model = genai.GenerativeModel("gemini-1.5-flash")

# ================== TTS SETUP ==================
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()
    engine.stop()   # IMPORTANT for Windows

# ================== LISTEN FUNCTION ==================
def listen():
    DURATION = 5
    SAMPLE_RATE = 44100

    print("🎙️ Listening...")
    audio = sd.rec(
        int(DURATION * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="int16"
    ) 
    sd.wait()

    sf.write("temp.wav", audio, SAMPLE_RATE)

    recognizer = sr.Recognizer()
    with sr.AudioFile("temp.wav") as source:
        audio_data = recognizer.record(source)

    try:
        text = recognizer.recognize_google(audio_data)
        print("📝 You said:", text)
        return text.lower()
    except:
        return ""

# ================== GEMINI AI FUNCTION ==================
def ask_gemini(query):
    response = model.generate_content(query)
    return response.text

# ================== COMMAND HANDLER ==================
def handle_command(text):

    if "open youtube" in text:
        speak("Opening YouTube")
        webbrowser.open("https://www.youtube.com")
        return True

    if "open google" in text:
        speak("Opening Google")
        webbrowser.open("https://www.google.com")
        return True

    if "open notepad" in text:
        speak("Opening Notepad")
        os.startfile("notepad")
        return True

    if "stop jarvis" in text or "exit" in text:
        speak("Goodbye")
        exit()

    return False

# ================== MAIN LOOP ==================
if __name__ == "__main__":

    speak("Initializing Jarvis")

    while True:
        query = listen()

        if query == "":
            speak("I didn't catch that")
            continue

        # Check if command
        is_command = handle_command(query)

        # If not a command → ask AI
        if not is_command:
            speak("Let me think")
            answer = ask_gemini(query)
            print("🤖 Gemini:", answer)
            speak(answer)
