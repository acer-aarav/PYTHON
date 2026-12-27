from datetime import datetime
import os
import psutil
import pyttsx3
import datetime
import speech_recognition as sr
import wikipedia
import webbrowser   
import ctypes as ct
import screen_brightness_control as sbc
import re
import pyautogui
import pyjokes
import cv2
import time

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

def take_screenshot():
    filename = f"screenshot_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    pyautogui.screenshot(filename)
    speak("screenshot saved.")

def take_photo():
    cap = cv2.VideoCapture(0)
    time.sleep(1)  # Camera ko ready hone ka 1 second do
    for _ in range(10):  # Shuru ke black/dark frames skip karo
        cap.read()
    ret ,  frame = cap.read()

    if ret:
        filename = f"photo_{datetime.datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
        cv2.imwrite(filename, frame)    
        print(f"photo saved{filename}")
        speak("photo capture and saved")
    cap.release()    

def lockscreen():
    speak("locking screen ")
    ct.windll.user32.LockWorkStation()

def tell_jokes():
    joke = pyjokes.get_joke()
    print("joke :",joke)
    speak(joke)    

def set_brightness(level):
    try:
        sbc.set_brightness(level)
        print(f"setting brightness {level}%")
        speak(f" brightness set to {level}.percent")
    except Exception as error:
        print(f"Unable to set brightness: {error}")
        speak("Sorry, I could not set the brightness.")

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
        elif"screenshot" in query:
            take_screenshot()  
        elif"lock screen" in query:
            lockscreen()      
        elif"increase brightness" in query:
            current = sbc.get_brightness()[0]
            new_level = min(100,current+20)
            set_brightness(new_level)

        elif"decrease brightness" in query:
            current = sbc.get_brightness()[0]
            new_level = max(0,current-20)
            set_brightness(new_level)  

        elif"joke" in query:
            tell_jokes()

        elif"photo" in query:
            take_photo()    

        elif 'exit' in query:
            speak("Goodbye sir . shutting down jarvis")
            break                                    