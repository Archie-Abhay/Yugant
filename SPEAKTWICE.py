import pyttsx3


engine = pyttsx3.init() #initialises the pyttsx

def speak(text):
    engine.say(text)
    engine.runAndWait()
    # engine.stop()

speak("hii")


speak("hii there")