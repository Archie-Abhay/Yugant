import sounddevice as sd
import soundfile as sf
import speech_recognition as sr
import pyttsx3
import numpy as np
import webbrowser
import os      #for system access
import musicLib


engine = pyttsx3.init() #initialises the pyttsx


def speak(text):
    engine.say(text)
    engine.runAndWait()
    # engine.stop()

def processCommand(c):
    if "open google" in c.lower():
        webbrowser.open("https://google.com")
    elif "open facebook" in c.lower():
        webbrowser.open("https://facebook.com")
    elif "open youtube" in c.lower():
        webbrowser.open("https://youtube.com")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://linkedin.com")
    # elif "open terminal" in c.lower():
    #     os.system("smart cmd")
    elif "vs code" in c.lower():
        os.system("code")
    elif "open notepad" in c.lower():
        os.system("notepad")
    


    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link = musicLib.music[song]
        webbrowser.open(link)

if(__name__=="__main__"):
    while True:
        speak("Initializing Yugant!.....")
        
        

        # Audio settings
        DURATION = 2 # seconds
        SAMPLE_RATE = 44100

        print("Speak now...")

        # Record audio
        audio = sd.rec(
            int(DURATION * SAMPLE_RATE),
            samplerate=SAMPLE_RATE,
            channels=1,
            dtype="int16"
            
        )
        sd.wait()  #Without this, Python continues executing before recording finishes.

        # Save to wav (SpeechRecognition needs a file)
        sf.write("temp.wav", audio, SAMPLE_RATE)   #Creates a standard WAV file Makes the audio compatible with recognition 
                                                #engines//cuz SpeechRecognition cannot read raw numpy arrays.
    

        print(" recognising....")

        # Speech to text
        recognizer = sr.Recognizer()       #Loads the audio file and Converts it into a format Google understands

        with sr.AudioFile("temp.wav") as source:
            audio_data = recognizer.record(source)  #Sends audio to Google servers and Gets back a Python string
            


        try:
            word = recognizer.recognize_google(audio_data)
            print("you said",word)
            if("yugant" in word.lower()):
                print("yes sir how can i help you!")
            elif(word.lower()=="stop"):
                print("Thank You Sir!")
                break
            else:
                processCommand(word)
    

               #listen for command
            

        except sr.UnknownValueError:
            print(" Could not understand audio")
        except sr.RequestError as e:
            print(" API error:", e)



    
