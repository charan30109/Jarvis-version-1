import pyautogui
import os
import time
from keyboard import write
from keyboard import press
import datetime
import speech_recognition as sr
import pyttsx3
listener = sr.Recognizer
speaker = pyttsx3.init()


def Living():
    try:
        os.system("TASKKILL /F /im HD-Player.exe")
    except Exception as e:
        print(e)
    pyautogui.doubleClick(x=98, y=767)
    time.sleep(3)
    write("blue")
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(30)
    pyautogui.click(x=1151, y=15)
    time.sleep(1)
    pyautogui.click(x=762, y=140)
    time.sleep(15)
    pyautogui.click(x=819, y=195)
def low():
    try:
        os.system("TASKKILL /F /im HD-Player.exe")
    except Exception as e:
        print(e)
    pyautogui.doubleClick(x=98, y=767)
    time.sleep(3)
    write("blue")
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(30)
    pyautogui.click(x=1151, y=15)
    time.sleep(1)
    pyautogui.click(x=762, y=140)
    time.sleep(15)
    pyautogui.click(x=608, y=250)

def m():
    try:
        os.system("TASKKILL /F /im HD-Player.exe")
    except Exception as e:
        print(e)
    pyautogui.doubleClick(x=98, y=767)
    time.sleep(3)
    write("blue")
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(30)
    pyautogui.click(x=1151, y=15)
    time.sleep(1)
    pyautogui.click(x=762, y=140)
    time.sleep(15)
    pyautogui.click(x=683, y=253)

def o():
    try:
        os.system("TASKKILL /F /im HD-Player.exe")
    except Exception as e:
        print(e)
    pyautogui.doubleClick(x=98, y=767)
    time.sleep(3)
    write("blue")
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(30)
    pyautogui.click(x=1151, y=15)
    time.sleep(1)
    pyautogui.click(x=762, y=140)
    time.sleep(15)
    pyautogui.click(734, y=255)

def f():
    try:
        os.system("TASKKILL /F /im HD-Player.exe")
    except Exception as e:
        print(e)
    pyautogui.doubleClick(x=98, y=767)
    time.sleep(3)
    write("blue")
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(30)
    pyautogui.click(x=1151, y=15)
    time.sleep(1)
    pyautogui.click(x=762, y=140)
    time.sleep(15)
    pyautogui.click(x=820, y=251)


listener = sr.Recognizer()

speaker =  pyttsx3.init()
""" RATE"""
rate = speaker.getProperty('rate')   # getting details of current speaking rate
speaker.setProperty('rate', 140)     # setting up new voice rate

"""VOICE"""
voices = speaker.getProperty('voices')       #getting details of current voice
#engine.setProperty('voice', voices[0].id)  #changing index, changes voices. o for male
speaker.setProperty('voice', voices[0].id)   #changing index, changes voices. 1 for female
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
        print("check your microphone")
    return command



def speak(text):
    speaker.say('yes boss '+text)
    speaker.runAndWait()

def speak_2(text):
    speaker.say(text)
    speaker.runAndWait()


import platform

speak_2("operating system is " + platform.system() + platform.release())
data = platform.version()
data = data.replace(".","point")
speak_2("system version is "+data)
speak_2("system machine is "+platform.machine())
