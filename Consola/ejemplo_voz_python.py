import pyttsx3

if __name__ == "__main__":
    engine = pyttsx3.init()
    voices = engine.getProperty('voices')
    engine.setProperty('voice', voices[0].id)
    engine.setProperty("rate", 550)
    engine.say("")
    engine.say("Hoy es Jueves 25")

    engine.runAndWait()