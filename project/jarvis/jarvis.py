import os
import psutil
import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser   

engine = pyttsx3.init('sapi5')  # Initialize TTS engine

voices = engine.getProperty('voices')
#print(voices[1].id)

engine.setProperty('voice', voices[1].id)  # Correct spelling

def speak(audio):
    engine.say(audio)
    engine.runAndWait()

def wishMe():
    hour = int(datetime.datetime.now().hour)
    if hour >=0 and hour < 12:
        speak("Good Morning!")
       
    elif hour >= 12 and hour < 18 :
        speak("Good Afternoon!")
        
    else:
        speak("Good Evening!")
    speak(" I am jarvis .please tell me how may i help you")


def system_status():
    cpu = psutil.cpu_percent(interval=1)
    ram = psutil.virtual_memory()
    ram_percent = ram.percent
    print("system monitor")
    print("cpu usage", cpu, "%")
    print("ram usage", ram_percent, "%")


def open_app(command):
    if "open chrome" in command:
        os.startfile(r"C:\ProgramData\Microsoft\Windows\Start Menu\Programs\Google Chrome.lnk")
        speak("opening chrome")
    elif "open calculator" in command:
        os.startfile("calc.exe")
        speak("opening calculator")
    elif "open microsoft store" in command:
        os.startfile("start ms-windows-store:")
        speak("opening store")
    elif "open clock" in command:
       os.startfile("start ms-clock:")
       speak("opening clock")

    else:
        speak("app not found")



def battery_status():
    battery = psutil.sensors_battery()

    if battery is not None:
        percent = battery.percent
        if battery.power_plugged:
            status = "charging"
        else:
            status = "not charging"
        message = f"Your battery is {percent} percent and is {status}."
        print(message)
        speak(message)
    else:
        speak("Sorry, battery information is not available.")

def takecommand():
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("listening......")
        r.pause_threshold = 1
        audio = r.listen(source)

    try:
        print("Recognizing.....")
        query = r.recognize_google(audio, language='en-in')
        print(f"user said: {query}\n")
    except Exception:
        print("say that again please....")
        return "None"
    return query

if __name__ == "__main__":
    wishMe()
    while True:
        query = takecommand().lower()

        if 'wikipedia' in query:
            speak("searching wikipedia....")
            query = query.replace("wikipedia", "")
            results = wikipedia.summary(query, sentences=2)
            speak("According to wikipedia")
            print(results)
            speak(results)

        elif 'open youtube' in query:
            webbrowser.open("youtube.com")
        elif 'open google' in query:
            webbrowser.open("google.com")
        elif 'open notepad' in query:
            webbrowser.open("notepad.com")

        elif 'chatgpt' in query:
            webbrowser.open("https://chat.openai.com/")
        elif 'open brave' in query:
            webbrowser.open("brave.com")
        elif 'time' in query:
            strTime = datetime.datetime.now().strftime("%H:%M:%S")
            print(f"Sir, the time is {strTime}")
            speak(f"Sir, the time is {strTime}")
        elif 'open vscode' in query:
            codePath = "C:\\Users\\HP\\AppData\\Local\\Programs\\Microsoft VS Code\\Code.exe"
            os.startfile(codePath)
        elif 'battery status' in query:
            battery_status()
        elif 'system status' in query:
            system_status()
        elif "open" in query:
            open_app(query)

        elif 'exit' in query:
            speak("Goodbye sir . shutting down jarvis")
            break                                    