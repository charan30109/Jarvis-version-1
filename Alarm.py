import os
from playsound import playsound
import datetime
import speech_recognition as sr
import pyttsx3


listener = sr.Recognizer()
speaker =  pyttsx3.init()
va_name = "jarvis"

def take_command():
    command = ''
    try:
        with sr.Microphone() as source:
            print("listening...")
            voice = listener.listen(source, timeout=3, phrase_time_limit=5)
            print("recognizing...")
            command = listener.recognize_google(voice)
            command = command.lower()
            print("user said" + command)
            if va_name in command:
                command = command.replace(va_name + ' ', '')
    except:
        print("wake up boss")
    return command


def speak(text):
    speaker.say('yes boss '+text)
    speaker.runAndWait()



Requested_Time = open("AlarmDataBase.txt","rt")

Time = Requested_Time.read()

time = str(Time)

delete_time = open("AlarmDataBase.txt","r+")

delete_time.truncate(0)
delete_time.close()

def Ring_Now(time):
    time_to_set = str(time)
    time_now = time_to_set.replace("jarvis", "")
    time_now = time_now.replace("set alarm for ", "")
    time_now = time_now.replace("set ", "")
    time_now = time_now.replace("alarm ", "")
    time_now = time_now.replace("for ", "")
    time_now = time_now.replace(" and ", ":")

    Alarm_Time = str(time_now)

    while True:
        current_time = datetime.datetime.now().strftime("%H:%M")
        if Alarm_Time == current_time:
            print("Wake Up Sir , It's Time To Work .")
            playsound("jarvis_alarm.mp3")
            ca = take_command()
            if "shutdown" in ca or "off" in ca:
                break
            else:
                pass

        elif Alarm_Time < current_time:
            print("Wake Up Sir , It's Time To Work .")
            playsound("jarvis_alarm.mp3")
            ca = take_command()
            if "shutdown" in ca or "off" in ca:
                break
            else:
                pass


Ring_Now(time)
date = int(datetime.datetime.now().date)
print(date)



