import sounddevice as sd
import soundfile as sf
import speech_recognition as sr
import pyttsx3
import numpy as np
import webbrowser
import os
import queue
import google.genai as genai
import threading

# ===================== GEMINI SETUP =====================
API_KEY = "PASTE_YOUR_API_KEY_HERE"
genai.Client(api_key=API_KEY)
model ="gemini-1.5-flash"

# ===================== TTS SETUP =====================
engine = pyttsx3.init()
engine.setProperty("rate", 170)

def speak(text):
    engine.say(text)
    engine.runAndWait()
    engine.stop()   # Windows fix

# ===================== AUDIO QUEUE =====================
audio_queue = queue.Queue()

def audio_callback(indata, frames, time, status):
    audio_queue.put(indata.copy())

# ===================== SPEECH RECOGNIZER =====================
recognizer = sr.Recognizer()
recognizer.energy_threshold = 300
recognizer.dynamic_energy_threshold = True

# ===================== REAL-TIME LISTENER =====================
def listen_realtime():
    with sd.InputStream(
        samplerate=16000,
        channels=1,
        dtype="int16",
        callback=audio_callback
    ):
        frames = []
        while True:
            data = audio_queue.get()
            frames.append(data)

            if len(frames) > 20:  # ~2 seconds of audio
                audio_np = np.concatenate(frames, axis=0)
                frames.clear()

                sf.write("temp.wav", audio_np, 16000)

                with sr.AudioFile("temp.wav") as source:
                    audio = recognizer.record(source)

                try:
                    text = recognizer.recognize_google(audio)
                    return text.lower()
                except:
                    pass

# ===================== GEMINI AI =====================
def ask_gemini(query):
    response = model.generate_content(query)
    return response.text.strip()

# ===================== COMMAND HANDLER =====================
def handle_command(text):

    if "open youtube" in text:
        speak("Opening YouTube")
        webbrowser.open("https://youtube.com")
        return True

    if "open google" in text:
        speak("Opening Google")
        webbrowser.open("https://google.com")
        return True

    if "open notepad" in text:
        speak("Opening Notepad")
        os.startfile("notepad")
        return True

    if "stop jarvis" in text or "exit" in text:
        speak("Goodbye")
        os._exit(0)

    return False

# ===================== MAIN =====================
if __name__ == "__main__":

    speak("Jarvis online. Say hey Jarvis to wake me.")

    while True:
        text = listen_realtime()
        print("Heard:", text)

        # -------- WAKE WORD --------
        if "hey jarvis" not in text:
            continue

        speak("Yes sir")

        # -------- COMMAND MODE --------
        command = listen_realtime()
        print("Command:", command)

        if command == "":
            speak("I didn't catch that")
            continue

        # Check commands first
        if not handle_command(command):
            speak("Let me think")
            answer = ask_gemini(command)
            print("Gemini:", answer)
            speak(answer)
