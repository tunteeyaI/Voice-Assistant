import speech_recognition as sr
import pyttsx3
import datetime

# initialize the text to speech(tts) engine
engine = pyttsx3.init()

# function to speak
def speak(text):
    print("Assistant:", text)
    engine.say(text)
    engine.runAndWait()

# initialize the recognizer
r = sr.Recognizer()

def listen():
    with sr.Microphone() as source:
        print("Listening...")
         # reduce background noise
        audio = r.listen(source)  # ✅ FIXED

        try:
            command = r.recognize_google(audio)  # offline recognizer
            print("You said:", command)
            return command.lower()
        except:
            return ""

# function to handle commands
def response(command):
    if "hello" in command or "hi" in command or "hey" in command:
        speak("Hello there! I am your assistant. How can I help you?")
    
    elif "time" in command:
        time = datetime.datetime.now().strftime("%H:%M")
        speak(f"The time is {time}")  # ✅ FIXED
    
    elif "date" in command:
        date = datetime.datetime.now().strftime("%Y-%m-%d")
        speak(f"The date is {date}")  # ✅ FIXED
    
    elif "name" in command:
        speak("You can call me Offline Assist")
    
    else:
        speak("I am not yet coded for that")

# main function
def main():
    speak("Assistant started...")
    
    while True:
        command = listen()
        
        # ✅ EXIT by VOICE
        if "exit" in command:
            speak("Goodbye!")
            break
        
        elif command:
            response(command)

# run program
main()