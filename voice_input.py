import speech_recognition as sr

recognizer = sr.Recognizer()

def recognize_voice():

    with sr.Microphone() as source:

        print("Speak Something...")

        audio = recognizer.listen(source)

        try:

            text = recognizer.recognize_google(audio)

            return text

        except sr.UnknownValueError:

            return "Voice not recognized"