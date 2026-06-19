import pyttsx3

engine = pyttsx3.init()

def speak(text):

    print(f"\nJarvis: {text}")

    if len(text) > 300:
        text = text[:300]

    engine.say(text)
    engine.runAndWait()