import speech_recognition as sr
import webbrowser 
import pyttsx3
import sounddevice as sd
import soundfile as sf
# import pocketsphinx

recognizer = sr.Recognizer() # recongniser object // recognise the word we say
engine = pyttsx3.init() #initialises the pyttsx

def speak(text):
    engine.say(text)
    engine.runAndWait()# prevents the fuction to be exit without executing


if(__name__=="__main__"):
    
    speak("Initializing Jarvis.....")
    while True:
        # listen for the wake word "jarvis"

        

        duration = 5  # seconds
        fs = 44100

        print("Recording...")
        audio = sd.rec(int(duration * fs), samplerate=fs, channels=1)
        sd.wait()
        sf.write("output.wav", audio, fs)
        print("Saved output.wav")


        # obtain audio from microphone
        r = sr.Recognizer()
        with sr.Microphone() as source:
            print("listening....")
            audio = r.listen(source)
            print(r.recognize_google(audio))
        
       
        #recongnise speech using Sphinx/amazon
        try:
            command = r.recognize_google(audio)
            print(command)
            # print("sphinx thinks you said"+r.recognize_google(audio))
        except sr.UnknownValueError:
            print("sphinx could not understand your audio")
        except sr.RequestError as e:
            print("sphinx error;{0}".format(e))
