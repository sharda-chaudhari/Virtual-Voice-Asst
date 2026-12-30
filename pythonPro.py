import os
import sys
import webbrowser
import pyttsx3
import datetime
import wikipedia
import speech_recognition as sr
import time
import pyaudio
import pyautogui
import psutil
import pyjokes
from speech_recognition import AudioData

engine = pyttsx3.init()
engine.setProperty('rate',140)
engine.setProperty('volume',0.7)
voices = engine.getProperty('voices')
engine.setProperty('voice',voices[1].id)



def speak(audio):
    engine.say(audio)
    engine.runAndWait()


speak("This is Alex")


def time():
    time_ = datetime.datetime.now().strftime("%I:%M:%S")
    print("Time is "+time_)
    speak("The current time is ")
    speak(time_)


def date():
    year = int(datetime.datetime.now().year)
    month = int(datetime.datetime.now().month)
    date = int(datetime.datetime.now().day)

    print("Today's Date Is "+str(date)+"/"+str(month)+"/"+str(year))

    speak("The current date is ")
    speak(date)
    speak(month)
    speak(year)


def wishme():
    speak("Welcome back sir!")
    print("Welcome back sir!")
    hour = datetime.datetime.now().hour

    if 6 <= hour < 12:
        print("Good Morning")
        speak("Good Morning")
    elif 12 <= hour < 18:
        print("Good Afternoon")
        speak("Good Afternoon")

    elif 18 <= hour <= 24:
        print("Good Evening")
        speak("Good Evening")

    else:
        print("Good night")
        speak("Good night")

    print("Friday at your service. How can I help you?")
    speak("Friday at your service. How can I help you?")



def screenshot():
    img = pyautogui.screenshot()
    img.save(r"C:\sempro\abc.png")  # file path where we want to save and provide image name
    print("Screenshot taken")

def open_application(application):
    if application.lower() == "camera":
        os.system("start microsoft.windows.camera:")
    elif application.lower() == "notepad":
        os.system("start notepad.exe")
    elif application.lower() == "calculator":
        os.system("start calc.exe")
    elif application.lower() == "command prompt":
        os.system("start cmd.exe")
    else:
        speak("Sorry, I can't open that application.")

def cpu():
    usage = str(psutil.cpu_percent())
    print("CPU is at "+usage)
    speak("CPU is at " + usage)
    battery = psutil.sensors_battery
    speak("CPU percentage is ")
    speak(psutil.cpu_percent())
    print("CPU Percent = "+str(psutil.cpu_percent()))
    print("CPU Times ")
    print(psutil.cpu_times())
    speak(psutil.cpu_times())
    stat = psutil.cpu_stats()
    print("CPU Statistics: ",stat)
    speak(stat)

def jokes():
    joke = pyjokes.get_joke()
    print(joke)
    speak(joke)



def takeCommand():
    try:  # It takes microphones recognition from the user and returns String output
        r = sr.Recognizer()
        mic = sr.Microphone(device_index=1)
        with mic as source:
            print("Listening...")
            r.adjust_for_ambient_noise(source)
            r.energy_threshold = 5000
            r.chunk_size = 1024  # Set the chunk size to 1024 bytes
            audio = r.listen(source, timeout=2)
            print("Recognizing...")
        squery = r.recognize_google(audio, language='en-in')
    except Exception as ex:
        # print(ex)
        speak("I didn't get that, say that Again Please")
        return "None"
    return str(squery)


 # open_application("notepad")

if __name__ == '__main__':
    clear = lambda: os.system('cls')

    wishme()

    while True:
        query = takeCommand().lower()
        print(query)

        if "time" in query:
            time()

        elif "date" in query:
            date()

        elif "offline" in query:
            sys.exit()


        elif "search in chrome" in query:
            url = "https://www.google.com/search?q=" + query.split("chrome")[1]
            webbrowser.open(url)
            search = query.split("chrome")
            try:
                speak(wikipedia.summary(search[1], sentences=2))
            except Exception as e:
                print(e)

        elif "logout" in query:
            os.system("shutdown -l")

        elif "shutdown" in query:
            os.system("shutdown /s /t 1")

        elif "restart" in query:
            os.system("shutdown /r /t 1")


        elif "remember this" in query:
            speak("What should i remember?")
            data = takeCommand()
            speak("you said me to remember" + data)
            remember = open("data.txt", "w")
            remember.write(data)
            remember.close()

        elif "do you know anything" in query:
            remember = open("data3.txt", "r")
            speak("you said me to remember that" + remember.read())

        elif "take a screenshot" in query:
            screenshot()
            speak("Done")

        elif "camera" in query:
                open_application("camera")

        elif "notepad" in query:
                open_application("notepad")

        elif "calculator" in query:
                open_application("calculator")

        elif "command prompt" in query:
                open_application("command prompt")


        elif "cpu" in query:
            cpu()

        elif "joke" in query:
            jokes()



