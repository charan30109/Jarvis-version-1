import pyperclip
from keyboard import write
from pywikihow import search_wikihow
import requests
from requests import exceptions
from requests.api import request
from keyboard import release
from os import startfile
from pyautogui import click
from keyboard import press
from playsound import playsound
from time import sleep
from keyboard import write
from pynput.mouse import Button,Controller
import speech_recognition as sr
import pyttsx3
import datetime as dt
import pywhatkit as pk
import wikipedia as wiki
import os
import random
from requests import get
import webbrowser
import pyjokes
import pyautogui
from pyautogui import hotkey
from subprocess import TimeoutExpired, call
import requests
from bs4 import BeautifulSoup
from selenium import webdriver 
from selenium.webdriver.common.keys import Keys 
from selenium.webdriver.chrome.options import Options 
import time
import PyPDF2 
from wikipedia.wikipedia import search
from googletrans import Translator
import instaloader
import sys
import cv2
from PyQt5 import QtWidgets,QtCore,QtGui
from PyQt5.QtCore import QTimer,QTime,QDate,Qt
from PyQt5.QtGui import QMovie
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *
from PyQt5.uic import loadUiType
from jarvisUi import Ui_jarvis
import operator
from pytube import YouTube

listener = sr.Recognizer()

speaker =  pyttsx3.init()
""" RATE"""
rate = speaker.getProperty('rate')   # getting details of current speaking rate
speaker.setProperty('rate', 140)     # setting up new voice rate

"""VOICE"""
voices = speaker.getProperty('voices')       #getting details of current voice
#engine.setProperty('voice', voices[0].id)  #changing index, changes voices. o for male
speaker.setProperty('voice', voices[1].id)   #changing index, changes voices. 1 for female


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


def Alarm(q):
    time = open("AlarmDataBase.txt","a")
    time.write(q)
    time.close()
    os.startfile("Alarm.py")

def date():
    date = dt.datetime.now().date()
    data_2 = str(date)
    speak("todays date is")
    speak_2(data_2)


def youtube():
    try:
        click(x=808, y=47)

        hotkey('ctrl', 'c')

        value = pyperclip.paste()

        Link = str(value)  # Important

        def Download(link):

            url = YouTube(link)

            video = url.streams.first()

            video.download('E:\\all desktop\\Youtube Videos Downloaded by Jarvis')

        Download(Link)

        speak_2("done boss i have saved the video")

    except Exception as e:
        speak_2("boss i was not able to download the video")
        print(e)
        pass




def Living():
    try:
        os.system("TASKKILL /F /im HD-Player.exe")
    except Exception as e:
        print(e)
    pyautogui.doubleClick(x=98, y=767)
    time.sleep(3)
    write("ld")
    time.sleep(2)
    pyautogui.press("enter")
    time.sleep(35)
    pyautogui.click(x=1151, y=15)
    time.sleep(1)
    pyautogui.click(x=762, y=140)
    time.sleep(19)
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


va_name = 'jarvis'

def nav_green_dot():
    startfile("C:\\Users\\admin\\AppData\\Local\\WhatsApp\\WhatsApp.exe")
    time.sleep(8)
    while True:
        try:
            speak("checking messages")
            time.sleep(5)
            position = pyautogui.locateOnScreen('green_dot.png', confidence=.7)
            pyautogui.moveTo(position[0:2])
            pyautogui.click()
            time.sleep(2)
            pyautogui.click(x=538, y=62)
            time.sleep(1)
            pyautogui.tripleClick(x=1047, y=348)
            pyautogui.rightClick(x=1047, y=348)
            pyautogui.press('ctrl')
            pyautogui.press('c')
            speak_2("you have a message from"+pyperclip.paste())
            pyautogui.click(x=996, y=56)
            time.sleep(1)
            pyautogui.tripleClick(x=513, y=680)
            pyautogui.rightClick(x=513, y=680)
            sleep(1)
            pyautogui.press('ctrl')
            pyautogui.press('c')
            speak_2("the message is"+pyperclip.paste())
            print(pyperclip.paste())
            time.sleep(5)
            speak("to reply please yes and to ignore say anything and to quit say quit or close")
            cc = take_command()
            if "quit" in cc or "close" in cc:
                break

            elif "yes" in cc:
                speak("what is the message boss")
                ca = take_command()
                a(ca)
            else:
                speak("ok boss")


        except Exception as e:
            print(e)
            speak_2("no new messages")

            speak("to recheck and to quit say quit or close")
            cc = take_command()
            if "quit" in cc or "close" in cc:
                break

            elif "yes" in cc:
                speak("what is the message boss")
                ca = take_command()
                a(ca)
            else:
                speak("ok boss")
            time.sleep(5)

def whatsapp(name,message):
    startfile("C:\\Users\\admin\\AppData\\Local\\WhatsApp\\WhatsApp.exe")
    time.sleep(10)
    click(x=229, y=109)
    time.sleep(1)
    write(name)
    time.sleep(3)
    click(x=239, y=254)
    time.sleep(2)
    click(852, y=701)
    time.sleep(1)
    write(message)
    time.sleep(5)
    click(1332, y=695)

def a(message):
    click(852, y=701)
    time.sleep(1)
    write(message)
    time.sleep(5)
    pyautogui.press('enter')

def Vcall(name):
    startfile("C:\\Users\\admin\\AppData\\Local\\WhatsApp\\WhatsApp.exe")
    time.sleep(6)
    click(x=229, y=109)
    time.sleep(1)
    write(name)
    time.sleep(3)
    click(x=239, y=254)
    time.sleep(3)
    click(x=1158, y=64)


def Ncall(name):
    startfile("C:\\Users\\admin\\AppData\\Local\\WhatsApp\\WhatsApp.exe")
    time.sleep(6)
    click(x=229, y=109)
    time.sleep(1)
    write(name)
    time.sleep(3)
    click(x=239, y=254)
    time.sleep(3)
    click(x=1204, y=60)

    

def news():
    Main = "http://newsapi.org/v2/top-headlines?sources=techcrunch&apikey=39b6f88ce81740618676508b5f22b6d0"
    main_page = requests.get(Main).json()
    articles = main_page["articles"]
    head = []
    day = ["first" , "second" , "third" , "fourth" , "fifth" , "sixth" , "seventh"  ,"eighth" , "ninth" , "teenth"]
    for ar in articles:
        head.append(ar["title"])

    for i in range (len(day)):
        speak_2(f"todays {day[i]} news is  {head[i]}")


def call_daddy():
    try:
        option = Options()
        option.add_argument("start-maximized")
        driver=webdriver.Chrome()


        driver.get('https://www.messenger.com/')

        email = "charan67196719@gmail.com"
        password = "jc6819**"

        email_xpath = '//*[@id="email"]'
        password_xpath = '//*[@id="pass"]'
        log1 = '//*[@id="loginbutton"]'
        daddy = '//*[@id="mount_0_0_UQ"]/div/div[1]/div/div[2]/div/div/div[1]/div[1]/div[1]/div/div/div/div[3]/div[1]/div[2]/div/div[1]/div/div/a/div/div[1]/div/svg/g/image'
        call = '//*[@id="mount_0_0_UQ"]/div/div[1]/div/div[2]/div/div/div[1]/div[1]/div[2]/div/div/div/div/div/div/div[1]/div/div[2]/div/div[2]/span/div/div'

        time.sleep(2)

        driver.find_element_by_xpath(email_xpath).send_keys(email)
        time.sleep(1)
        driver.find_element_by_xpath(password_xpath).send_keys("68196819")
        time.sleep(5)
        driver.find_element_by_xpath(log1).click()
        time.sleep(5)
        driver.find_element_by_xpath(daddy).click()
        time.sleep(5)
        driver.find_element_by_xpath(call).click()






    except Exception as e:
        print(e)
        speak("sir iwas not able to tweet ")




def send_tweet(message):
    try:
        def account_info():
            with open('accountdetails.txt', 'r') as f:
                info = f.read().split()
                email = info[0]
                password = info[1]
            return email, password

        email, password = account_info()

        tweet = message

        option = Options()
        option.add_argument("start-maximized")
        driver = webdriver.Chrome()

        driver.get('https://twitter.com/login')

        email_xpath = '//*[@id="react-root"]/div/div/div[2]/main/div/div/div[2]/form/div/div[1]/label/div/div[2]/div/input'
        password_xpath = '//*[@id="react-root"]/div/div/div[2]/main/div/div/div[2]/form/div/div[2]/label/div/div[2]/div/input'
        login_xpath = '//*[@id="react-root"]/div/div/div[2]/main/div/div/div[2]/form/div/div[3]/div/div'

        time.sleep(2)

        driver.find_element_by_xpath(email_xpath).send_keys(email)
        time.sleep(0.5)
        driver.find_element_by_xpath(password_xpath).send_keys(password)
        time.sleep(0.5)
        driver.find_element_by_xpath(login_xpath).click()

        #tweet_xpath = '//*[@id="react-root"]/div/div/div[2]/header/div/div/div/div[1]/div[3]/a/div/svg/g/path'
        message_xpath = '//*[@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[2]/div/div[2]/div[1]/div/div/div/div[2]/div[1]/div/div/div/div/div/div/div/div/label/div[1]/div/div/div/div/div[2]/div/div/div/div'
        post_xpath = '//*[@id="react-root"]/div/div/div[2]/main/div/div/div/div/div/div[2]/div/div[2]/div[1]/div/div/div/div[2]/div[3]/div/div/div[2]/div[3]'

        #driver.find_element_by_xpath(tweet_xpath).click()
        driver.find_element_by_xpath(message_xpath).send_keys(tweet)
        driver.find_element_by_xpath(post_xpath).click()








    except Exception as e:
        print(e)
        speak("sir iwas not able to tweet ")







class MainThread(QThread):
    def __init__(self) :
        super(MainThread,self).__init__()
        pyautogui.press('esc')
    def take_command(self):
        command = ''
        try:
            with sr.Microphone() as source:
                print("listening...")
                voice = listener.listen(source,timeout = 3, phrase_time_limit = 5 )
                print("recognizing...")
                command = listener.recognize_google(voice)
                command = command.lower()
                print("user sait:" + command)
                if va_name in command:
                    command = command.replace(va_name + ' ', '')
        except:
            print("check your microphone")
        return command


    def run(self):
        # self.TaskExecution()
        speak("please say wake up to start")
        while True:
            cc = self.take_command()
            if "wake up" in cc or "jarvis" in cc:
                speak("welcome back boss")
                self.TaskExecution()
            elif "close" in cc:
                speak("good bye boss")
                playsound("jarvis_disconnected.mp3")
                sys.exit()



    def wish(self):
        hour = int(dt.datetime.now().hour)
        cur_time = dt.datetime.now().strftime("%I:%M %p")

        if hour>=0 and hour<=12:
            speak_2("good morning boss, i am back online")
            speak_2(f"its {cur_time}")

        elif hour>=12 and hour<=18:
            speak_2("good afternoon boss, i am back online")
            speak_2(f"its {cur_time}")
        else:
            speak_2("good evening boss, i am back online")
            speak_2(f"its {cur_time}")

    def pdf(self):
        book = open('py1.pdf','rb')
        pdfreader = PyPDF2.PdfFileReader(book)
        pages = pdfreader.numPages
        speak(F"total number of pages are{pages}")
        speak_2("please enter the page you want to read boss")
        pg = int(input("enter page here: "))
        page = pdfreader.getPage(pg)
        text = page.extractText()
        speak_2("here is the pdf boss"+text)



    def TaskExecution(self):
        self.wish()
        while True:
            self.user_comand = self.take_command()
            if 'you can go to sleep'  in self.user_comand or "you can sleep now" in self.user_comand:
                print("see you again boss. i will be there when ever you call me.")
                speak("see you again boss. i will be there when ever you call me.")
                break

            elif "date" in self.user_comand:
                date()

            elif "open" in self.user_comand:
                self.user_comand = self.user_comand.replace("open","")
                if self.user_comand == "":
                    speak_2(" boss you have not told any thing to open please try it again")
                else:
                    pyautogui.doubleClick(x=185, y=1080)#185 Y: 1066
                    sleep(2)
                    write(self.user_comand)
                    sleep(2)
                    pyautogui.press("enter")
                    speak_2(f"boss i have opened {self.user_comand}")

            elif 'time' in self.user_comand:
                cur_time = dt.datetime.now().strftime("%I:%M %p")
                print(cur_time)
                speak(cur_time)
            elif 'play on youtube' in self.user_comand:
                self.user_comand = self.user_comand.replace('play on youtube ', '')
                print("playing" + self.user_comand)
                speak("playing " + self.user_comand + ' enjoy boss')
                pk.playonyt(self.user_comand)
                break
            elif 'search for' in self.user_comand or 'search' in self.user_comand:
                self.user_comand = self.user_comand.replace('search for', '')
                self.user_comand = self.user_comand.replace('search', '')
                self.user_comand = self.user_comand.replace('google ', '')
                speak("searching for " + self.user_comand)
                pk.search((self.user_comand))
            elif 'what is a' in self.user_comand or "what is an" in self.user_comand or "who is" in self.user_comand or "who was" in self.user_comand:
                try:
                    self.user_comand = self.user_comand.replace('what is a', '')
                    self.user_comand = self.user_comand.replace('what is an', '')
                    self.user_comand = self.user_comand.replace('who is', '')
                    self.user_comand = self.user_comand.replace('who was', '')
                    speak("this is what i got in web")
                    info = wiki.summary(self.user_comand, 3)
                    print(info)
                    #speak("according to wikipedia")
                    speak_2(info)

                except:
                    self.user_comand = self.user_comand.replace('what is a', '')
                    self.user_comand = self.user_comand.replace('what is an', '')
                    self.user_comand = self.user_comand.replace('who is', '')
                    self.user_comand = self.user_comand.replace('who was', '')
                    speak_2(f"sorry boss i was not able to find {self.user_comand}")
            elif 'what are you doing' in self.user_comand:
                self.user_comand = self.user_comand .replace('what are you doing ','')
                speak_2("nothing boss just doing my works")
            elif 'who are you' in self.user_comand:
                speak_2("boss i am your virtual voice assistant names as jarvis versoin 1 ")
            elif 'what is your name' in self.user_comand:
                speak_2("my name is jarvis boss")
            elif 'who made you' in self.user_comand:
                speak_2("kuracha charan sai sagar build me son of k kalyan sagar")

            elif "type" in self.user_comand or "typing" in self.user_comand:
                speak("activated the typing mode")
                while True:
                    ca = self.take_command()
                    if "close" in ca or "exit" in ca:
                        speak("i have closed the typing mode")
                        break
                    else:
                        write(ca)


            elif 'open youtube' in self.user_comand:
                webbrowser.open("https://www.youtube.com/")
                speak("opening youtube")

            elif 'open code' in self.user_comand:
                webbrowser.open("https://code.whitehatjr.com/s/dashboard")
                speak("opening whitehat")

            elif 'open insta' in self.user_comand:
                webbrowser.open("https://www.instagram.com/")
                speak("opening whitehat")


            elif 'open whatsapp' in self.user_comand:
                webbrowser.open("https://web.whatsapp.com/")
                speak("opening whatsapp")


            elif 'open makemytrip' in self.user_comand:
                webbrowser.open("https://www.makemytrip.com/")
                speak("opening makemytrip")

            elif "cute" in self.user_comand:
                speak_2("no boss you are cute")

            elif "fuck" in self.user_comand:
                speak_2("you should not speak that word boss")

            elif 'send message' in self.user_comand:
                speak("please tell me to whom boss")
                cc =self.take_command()
                speak("please tell me what is the message")
                yy = self.take_command()
                whatsapp(cc,yy)
                speak("message sent")

            elif "shutdown" in self.user_comand:
                speak("shutting down boss")
                pk.shutdown(time = 100)
            elif "cancel" in self.user_comand:
                speak("cancelling shutdown function boss")
                pk.cancelShutdown()
            elif "discord" in self.user_comand:
                speak("boss these is python bulders discord boss let us also jion boss")
                pk.join_discord()
            elif "give me" in self.user_comand:
                speak("giving you suit mark 95 is ready to launch")

            elif "open notepad" in self.user_comand:
                npath = 'C:\\Windows\\system32\\notepad.exe'
                speak("opening note pad boss")
                os.startfile(npath)
            elif "close notepad" in self.user_comand:
                speak("closing notepad")
                os.system('taskkill /f /im notepad.exe')


            elif "open command" in self.user_comand:
                os.system("start cmd")

            elif "open chrome" in self.user_comand:
                self.user_comand = self.user_comand.replace("open","")
                npath = 'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe'
                speak("opening "+self.user_comand+" boss")
                os.startfile(npath)

            elif "close chrome" in self.user_comand:
                speak("closing chrome")
                os.system('taskkill /f /im chrome.exe')



            elif "open autocad" in self.user_comand:
                self.user_comand = self.user_comand.replace("open","")
                npath = 'C:\\Program Files\\Autodesk\\AutoCAD 2020\\acad.exe'
                speak("opening "+self.user_comand+" boss")
                os.startfile(npath)

            elif "close autocad" in self.user_comand:
                speak("closing autocad")
                os.system('taskkill /f /im autocad.exe')

            elif "open pycharm" in self.user_comand:
                self.user_comand = self.user_comand.replace("open","")
                npath = 'C:\\Program Files\\JetBrains\\PyCharm Community Edition 2021.1.1\\bin\\pycharm64.exe'
                speak("opening "+self.user_comand+" boss")
                os.startfile(npath)

            elif "close pycharm" in self.user_comand:
                speak("closing pycharm")
                os.system('taskkill /f /im pycharm.exe')

            elif "open edge" in self.user_comand:
                self.user_comand = self.user_comand.replace("open","")
                npath = 'C:\\Program Files (x86)\\Microsoft\\Edge\\Application\\msedge.exe'
                speak("opening "+self.user_comand+" boss")
                os.startfile(npath)

            elif "close edge" in self.user_comand:
                speak("closing microsoft edge")
                os.system('taskkill /f /im msedge.exe')

            elif "open word" in self.user_comand:
                self.user_comand = self.user_comand.replace("open","")
                npath = 'C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Microsoft Office\\Microsoft Word 2010'
                speak("opening "+self.user_comand+" boss")
                os.startfile(npath)

            elif "close word" in self.user_comand:
                speak("closing microsoft word")
                os.system('taskkill /f /im Microsoft Word 2010')

            elif "open excel" in self.user_comand:
                self.user_comand = self.user_comand.replace("open","")
                npath = 'C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Microsoft Office\\Microsoft Excel 2010'
                speak("opening "+self.user_comand+" boss")
                os.startfile(npath)

            elif "close excel" in self.user_comand:
                speak("closing microsoft excel")
                os.system('taskkill /f /im Microsoft Excel 2010')

            elif "open powerpoint" in self.user_comand:
                self.user_comand = self.user_comand.replace("open", "")
                npath = 'C:\\ProgramData\\Microsoft\\Windows\\Start Menu\\Programs\\Microsoft Office\\Microsoft PowerPoint 2010'
                speak("opening " + self.user_comand + " boss")
                os.startfile(npath)

            elif "close powerpoint" in self.user_comand:
                speak("closing powerpoint")
                os.system('taskkill /f /im Microsoft PowerPoint 2010')

            elif "open visual" in self.user_comand:
                self.user_comand = self.user_comand.replace("open", "")
                npath = 'C:\\Users\\admin\\AppData\\Local\\Programs\\Microsoft VS Code\\Code'
                speak("opening " + self.user_comand + " boss")
                os.startfile(npath)

            elif "close visual" in self.user_comand:
                speak("closing visual studio code")
                os.system('taskkill /f /im Visual Studio Code')

            elif "play music" in self.user_comand:
                music_dir = "C:\\Users\\admin\\Music"
                song = os.listdir(music_dir)
                rd = random.choice(song)
                os.startfile(os.path.join(music_dir , rd))

            elif "i have to rest" in self.user_comand or "tiered" in self.user_comand:
                speak_2("boss should i play music for you")
                cc = self.take_command()
                if "yes" in cc:
                    music_dir = "C:\\Users\\admin\\Music"
                    song = os.listdir(music_dir)
                    rd = random.choice(song)
                    os.startfile(os.path.join(music_dir, rd))

                else:
                    speak("ok boss then please go and sleep should i shutdown the system ?")
                    ca = self.take_command()
                    if "yes" in ca:
                        speak("shutting down boss")
                        pk.shutdown(time=100)
                    else:
                        speak("ok boss do you want to do work")

                        ch = self.take_command()
                        if "yes" in ch or "i want to do work" in ch:
                            speak_2("boss you are tiered please go and sleep i am doing overwrite with you permision")
                            vv = self.take_command()
                            if "yes" in vv or "giving" in vv or "granted" in vv or "ok" in vv:
                                speak("i am sleeping and system is will be also on sleep mode")
                                os.system("rundll32.exe powrprof.dll, SetSuspendState 0,1,0")
                                break
                            else:
                                speak("its your wish but my advice is to you go to sleep because you health is also very important")
                                speak_2("if you want to sleep than tell me to shutdowm or to sleep the system")

            elif "i am bored" in self.user_comand:
                speak_2("boss should i play music for you")
                cc = self.take_command()
                if "yes" in cc:
                    music_dir = "C:\\Users\\admin\\Music"
                    song = os.listdir(music_dir)
                    rd = random.choice(song)
                    os.startfile(os.path.join(music_dir, rd))
                elif "no" in cc:
                    speak("your wish")

            elif "i love you" in self.user_comand:
                speak_2("i also love you too boss")

            elif "i do not like you" in self.user_comand:
                speak_2("sorry for that boss")

            elif "who is better" in self.user_comand or "alexa" in self.user_comand or "siri" in self.user_comand or "google asstaint" in self.user_comand:
                speak_2("boss every one are very userful and all are equal boss")

            elif "ip address" in self.user_comand:
                ip = get('https://api.ipify.org').text
                print(f"your ip address is {ip}")
                speak(f"your ip address is {ip}")

            elif "set alarm" in self.user_comand:
                speak("when to set alarm")
                cc = self.take_command()
                Alarm(cc)

            elif "stop alarm" in self.user_comand or "stop music" in self.user_comand:
                os.system('taskkill /f /im vlc.exe')


            elif "tell me a joke" in self.user_comand:
                joke = pyjokes.get_joke()
                speak("a joke is ready for you boss")
                speak_2(joke)

            elif "shutdown the system" in self.user_comand:
                speak("shutting down , bye boss ")
                os.system("shutdown /s /t 5")

            elif "restart the system" in self.user_comand:
                speak("restarting down")
                os.system("shutdown /r /t 5")



            elif "where i am" in self.user_comand or "where we are" in self.user_comand or "where am i" in self.user_comand:
                speak("let me just check")
                try:
                    ipAdd = get('https://api.ipify.org').text
                    print(ipAdd)
                    url = 'https://get.geojs.io/v1/ip/geo/'+ipAdd+'.json'
                    geo_requests = requests.get(url)
                    geo_data = geo_requests.json()
                    city = geo_data['city']
                    #state = geo_data['state']
                    country = geo_data['country']
                    print(city,country)
                    speak_2(f"boss i am not sure but we are at {city} city and {country} country")
                except Exception as e:
                    print(e)
                    speak_2("boss i was not able to find location due to network issue")


            elif "set system to sleep" in self.user_comand:
                os.system("rundll32.exe powrprof.dll, SetSuspendState 0,1,0")

            elif "switch window" in self.user_comand:
                pyautogui.keyDown('Alt')
                pyautogui.keyDown('Tab')
                pyautogui.keyUp('Alt')

            elif "tell me news" in self.user_comand:
                speak("todays latest news are")
                news()

            elif "send on twitter" in self.user_comand:
                speak("what is the tweet")
                cc = self.take_command().lower()
                send_tweet(cc)
            elif "profile in instagram" in self.user_comand or "instagram profile" in self.user_comand:
                speak("please enter username correctly")
                name = input("pls enter user name here ")
                webbrowser.open(f'www.instagram.com/{name}')
                speak(f'here is user profile of {name}')
                downloadornot = self.take_command().lower()
                if 'yes' in downloadornot:
                    mod = instaloader.instaloader()
                    mod.download_profile(name,profile_pic_only=True)

                else:
                    pass


            elif "take screenshot" in self.user_comand or "take a screenshot" in self.user_comand:
                speak("please tell me what is the name of the screenshot")
                name = self.take_command().lower()
                speak("please hold the screen for few seconds i am taking screenshot")
                img = pyautogui.screenshot()
                img.save(f"{name}.png")
                speak_2("i am done boss, i have saved screenshot on our main file, i am ready for the next command")





            elif "hide" in self.user_comand or "unhide" in self.user_comand:
                speak("please tell me that should i hide this folder or make it visible to everyone")
                cc = self.take_command().lower()
                if "hide" in cc:
                    os.system('attrib +h /s /d')
                    speak("i have hided folder")

                elif "visible" in cc:
                    os.system('attrib -h /s /d')
                    speak("now this folder will be visble for everyone")

                elif "leave" in cc or "cancel" in self.user_comand:
                    speak("the operation is canceled")

            elif "what can you do for me" in self.user_comand:
                speak_2("boss i can do many things please tell me how can i help you")
            elif "thank you" in self.user_comand or 'thanks' in self.user_comand:
                    speak_2("its my work to serve you boss is there anything else i can help you with")

            elif "hello jarvis" in self.user_comand:
                speak("please tell me how can i help you")

            elif "thank" in self.user_comand:
                speak_2("boss its my job to help you, please tell how can i help u")

            elif "can you caluclate" in self.user_comand or "do caluclations" in self.user_comand:
                try:
                    r = sr.Recognizer()
                    with sr.Microphone() as source:
                        speak("please tell me what to caluclate, example 3 plus 3 ")
                        print("listening...")
                        r.adjust_for_ambient_noise(source)
                        audio  = r.listen(source)
                    mystring = r.recognize_google(audio)
                    print(mystring)
                    def get_orperator_fn(op):
                        return{
                            '+': operator.add,
                            '-': operator.sub,
                            'x': operator.mul,
                            'divided': operator.truediv,

                        }[op]
                    def eval_binary_expr(op1,oper,op2):
                        op1,op2 = int(op1),int(op2)
                        return get_orperator_fn(oper)(op1,op2)
                    speak("your reasult is")
                    speak_2(eval_binary_expr(*(mystring.split())))
                except Exception as e:
                    print(e)
                    speak_2("boss i was not able to claculate sorry boss")
            elif "temperature" in self.user_comand:
                search = "temperature"
                url = f"https://www.google.com/search?q={search}"
                r = requests.get(url)
                data = BeautifulSoup(r.text,"html.parser")
                temp = data.find("div",class_="BNeawe").text
                speak(f"current {search} is {temp}")

            elif "activate how to do mode" in self.user_comand:
                speak("i have activated how to do mode so what to search boss please tell me")
                how = self.take_command()
                try:
                    max_results = 1
                    how_to = search_wikihow(how,max_results)
                    assert len(how_to) == 1
                    how_to[0].print()
                    speak_2(how_to[0].summary)
                except Exception as e:
                    print(e)
                    speak_2("soory boss i was not able to do task")

            elif "battery" in self.user_comand or "power" in self.user_comand:
                try:
                    import psutil
                    battery = psutil.sensors_battery()
                    persentage = battery.percent
                    speak(f"the battery power is now {persentage}")
                    if persentage>75:
                        speak_2("boss we can do our  work boss we are having suffficient power")
                    elif persentage<75 and persentage>50:
                        speak_2("boos we can do our work but its is better to charge the system")
                    elif persentage<50 and persentage>15:
                        speak_2("boss we do not have sufficient power please charge the system")
                    else:
                        speak_2("boss please charge the system we do not have power anytime it can shutdown")

                except Exception as e:
                    print(e)
                    speak_2("soory boss i was not able to check battery percent")

            elif "speed test" in self.user_comand:
                import speedtest
                st = speedtest.Speedtest()
                dl = st.download()
                up = st.upload()
                speak(f"the download speed is {dl} bits and the upload speed is {up} bits")
                print(dl)
                print(up)

            elif "correct speed" in self.user_comand:
                try:
                    speed = os.system('cmd /k "speedtest"')
                    speak(f"the speed is {speed}")
                    print(speed)


                except:
                    speak_2("soory boss i was not able to find speed")


            elif "change voice to male" in self.user_comand:
                voices = speaker.getProperty('voices')  # getting details of current voice
                speaker.setProperty('voice', voices[1].id)  # changing index, changes voices. 1 for female
                speak("i have changed my voice to male")

            elif "change voice to female" in self.user_comand:
                voices = speaker.getProperty('voices')  # getting details of current voice
                speaker.setProperty('voice', voices[2].id)  # changing index, changes voices. 1 for female
                speak("i have changed my voice to female")

            elif "open camera" in self.user_comand:
                cap = cv2.VideoCapture(0)
                while True:
                    ret,img = cap.read()
                    cv2.imshow('webcam',img)
                    k = cv2.waitKey(50)
                    if k == 27:
                        break;
                    cap.release()
                    cv2.destroyAllWindows()

            elif "call daddy" in self.user_comand:
                speak("calling daddy")
                Ncall("Kalyan sagar")


            elif "volume up" in self.user_comand:
                pyautogui.press('volumeup')

            elif "volume down" in self.user_comand:
                pyautogui.press('volumedown')

            elif "volume mute" in self.user_comand:
                pyautogui.press('volumemute')

            elif 'open mobile camera' in self.user_comand:
                import urllib.request
                import numpy as np
                import time
                url = "http://192.168.29.16:8080/shot.jpg"
                while True:
                    img_arr = np.array(bytearray(urllib.request.urlopen(url).read()),dtype=np.unitB)
                    img = cv2.imdecode(img_arr,-1)
                    cv2.imshow('IPWebcam',img)
                    q = cv2.waitKey()
                    if q == ord("q"):
                        break
                cv2.destroyAllWindows()

            elif "class" in self.user_comand:
                speak("which class boss")
                cc = self.take_command()
                if "whitehat" in cc or "coding" in cc:
                    webbrowser.open("https://code.whitehatjr.com/s/dashboard")
                    speak("bye boss i will be on sleep mode please go to class")
                    break

                elif "no" in cc or "i do not" in cc:
                    speak("cancelling the opreation names as class")


                elif "tuition" in cc:
                    webbrowser.open("https://web.whatsapp.com/")
                    sleep(16)
                    pyautogui.click(x=152, y=181)
                    sleep(6)
                    write("Tituation Sir")
                    sleep(6)
                    pyautogui.click(x=253, y=329)
                    sleep(6)
                    pyautogui.click(x=732, y=582)
                    sleep(6)
                    pyautogui.click(x=908, y=223)
                    sleep(6)
                    pyautogui.click(x=946, y=407)
                    sleep(6)
                    pyautogui.click(x=660, y=566)
                    sleep(6)
                    pyautogui.click(x=717, y=503)
                    while True:
                        cc = self.take_command()
                        if "charan" in cc or "hello" in cc:
                            pyautogui.click(x=568, y=721)
                            speak_2("hi sir i am jarvis Virtual assistant made by charan and please wait a second he is coming back")
                            pyautogui.click(x=568, y=721)
                        elif "close" in cc:
                            speak_2("ok boss i will be on sleep when ever you will call then i will be there")
                            break
                elif "physics" in cc:
                    from classes import phy
                    link = phy()
                    webbrowser.open(link)
                    sleep(8)

                    while True:
                        cc = take_command()

                        if "charan" in cc or "hello" in cc:
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")
                            speak_2("hi sir i am jarvis Virtual assistant made by charan and please wait a second he is coming back")
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")

                        if "close" in cc:
                            speak("please go to class i will be on sleep mode")
                            break



                elif "maths" in cc:
                    import classes
                    link = classes.maths()
                    webbrowser.open(link)
                    sleep(8)

                    while True:
                        cc = take_command()

                        if "charan" in cc or "hello" in cc:
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")
                            speak_2(
                                "hi sir i am jarvis Virtual assistant made by charan and please wait a second he is coming back")
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")

                        if "close" in cc:
                            speak("please go to class i will be on sleep mode")
                            break

                elif "biology" in cc:
                    import classes
                    link = classes.bio()
                    webbrowser.open(link)
                    sleep(8)

                    while True:
                        cc = take_command()

                        if "charan" in cc or "hello" in cc:
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")
                            speak_2(
                                "hi sir i am jarvis Virtual assistant made by charan and please wait a second he is coming back")
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")

                        if "close" in cc:
                            speak("please go to class i will be on sleep mode")
                            break

                elif "english" in cc:
                    from classes import eng
                    link = eng()
                    webbrowser.open(link)
                    sleep(8)

                    while True:
                        cc = take_command()

                        if "charan" in cc or "hello" in cc:
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")
                            speak_2(
                                "hi sir i am jarvis Virtual assistant made by charan and please wait a second he is coming back")
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")

                        if "close" in cc:
                            speak("please go to class i will be on sleep mode")
                            break

                elif "social" in cc or "science" in cc or "sst" in cc:
                    from classes import sst
                    link = sst()
                    webbrowser.open(link)
                    sleep(8)

                    while True:
                        cc = take_command()

                        if "charan" in cc or "hello" in cc:
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")
                            speak_2(
                                "hi sir i am jarvis Virtual assistant made by charan and please wait a second he is coming back")
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")

                        if "close" in cc:
                            speak("please go to class i will be on sleep mode")
                            break

                elif "hindi" in cc:
                    import classes
                    link = classes.hin()
                    webbrowser.open(link)
                    sleep(8)

                    while True:
                        cc = take_command()

                        if "charan" in cc or "hello" in cc:
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")
                            speak_2(
                                "hi sir i am jarvis Virtual assistant made by charan and please wait a second he is coming back")
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")

                        if "close" in cc:
                            speak("please go to class i will be on sleep mode")
                            break

                elif "chemistry" in cc:
                    import classes
                    link = classes.c()
                    webbrowser.open(link)
                    sleep(8)

                    while True:
                        cc = take_command()

                        if "charan" in cc or "hello" in cc:
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")
                            speak_2(
                                "hi sir i am jarvis Virtual assistant made by charan and please wait a second he is coming back")
                            press("alt")
                            press("a")
                            release("alt")
                            release("a")

                        if "close" in cc:
                            speak("please go to class i will be on sleep mode")
                            break

                break

            elif "single click" in self.user_comand:
                mouse = Controller()
                mouse.click(Button.left,1)

            elif "double click" in self.user_comand:
                mouse = Controller()
                mouse.click(Button.left,2)

            elif "right click" in self.user_comand:
                mouse = Controller()
                mouse.click(Button.right,1)

            elif "scroll up" in self.user_comand:
                mouse = Controller()
                mouse.scroll(0, 10)

            elif "scroll down" in self.user_comand:
                mouse = Controller()
                mouse.scroll(0, -10)

            elif "scroll right" in self.user_comand:
                mouse = Controller()
                mouse.scroll(10,0)

            elif "scroll left" in self.user_comand:
                mouse = Controller()
                mouse.scroll(-10,0)

            elif "video call" in self.user_comand:
                speak("to whom boss")
                cc = self.take_command()
                Vcall(cc)
                speak_2("done boss i will be on sleep mode when ever you need me just call me")
                break

            elif "activate repeat mode" in self.user_comand:
                speak("i have activated repat mode")
                while True:
                    ca = self.take_command()
                    speak_2(ca)
                    if "close" in ca or "exit" in ca:
                        speak("i have exited the repeat mode")
                        break



            elif "voice call" in self.user_comand:
                speak("to whom boss")
                cc = self.take_command()
                Ncall(cc)
                speak_2("done boss i will be on sleep mode when ever you need me just call me")
                break

            elif "check messages" in self.user_comand:
                nav_green_dot()

            elif "on light" in self.user_comand:
                speak("turning on the light")
                Living()

            elif "low" in self.user_comand:
                speak("adusting the light brightness")
                low()

            elif "medium" in self.user_comand:
                speak("adusting the light brightness")
                m()

            elif "75" in self.user_comand:
                speak("adusting the light brightness")
                o()

            elif "full" in self.user_comand:
                speak("adusting the light brightness")
                f()

            elif "of light" in self.user_comand:
                speak("turning of the light")
                Living()


            elif "set reminder" in self.user_comand or "reminder me that" in self.user_comand or "reminder that" in self.user_comand or "add reminder" in self.user_comand:
                speak("what to remind boss")
                tt =self.take_command()
                tt.replace("remind me that" ,"")
                r = open("data.txt","w")
                r.write(tt)
                r.close()
                speak("i noted down boss when erver you will ask me than i will remind you boss")

            elif "remind me" in self.user_comand or "i have told" in self.user_comand:
                w = open("data.txt","r")
                speak(f"you told to remind you that {w.read()}")

            elif "clear reminder" in self.user_comand or "clear reminders" in self.user_comand or "remove reminder" in self.user_comand or "remove reminders" in self.user_comand:
                file = open("data.txt", "r+")
                file.truncate(0)
                file.close()
                speak("i have cleared the reminders")

            elif "this is what we worked today" in self.user_comand or "todays work" in self.user_comand or "do you know what we did today" in self.user_comand:
                speak("what we did today boss")
                tt =self.take_command()
                tt.replace("we worked" ,"")
                tt.replace("that" ,"")
                r = open("what.txt","w")
                r.write(tt)
                r.close()
                speak_2("ok boss thats really cool!")

            elif "what we worked" in self.user_comand or "what we were working" in self.user_comand:
                w = open("what.txt","r")
                speak(f"you told that {w.read()}")

            elif "download video" in self.user_comand or "video" in self.user_comand:
                youtube()

            elif "normal voice" in self.user_comand:
                voices = speaker.getProperty('voices')  # getting details of current voice
                # engine.setProperty('voice', voices[0].id)  #changing index, changes voices. o for male
                speaker.setProperty('voice', voices[0].id)  # changing index, changes voices. 1 for female

            elif "normal female voice" in self.user_comand:
                voices = speaker.getProperty('voices')  # getting details of current voice
                # engine.setProperty('voice', voices[0].id)  #changing index, changes voices. o for male
                speaker.setProperty('voice', voices[3].id)  # changing index, changes voices. 1 for female

            elif "which song is this" in self.user_comand or "search song" in self.user_comand:
                speak("please sing the song you can sing little bit also or you can say the tittle")
                cc = self.take_command()
                pk.search((cc))

            elif "sing a song" in self.user_comand:
                """ RATE"""
                rate = speaker.getProperty('rate')  # getting details of current speaking rate
                speaker.setProperty('rate', 100)  # setting up new voice rate
                speak_2('''Twinkle, twinkle, little star How I wonder what you are , Up above the world so high Like a diamond in the sky''')
                speak_2("Twinkle, twinkle, little star How I wonder what you are Up above the world so high Like a diamond in the sky")
                speak_2("Twinkle, twinkle, little star How I wonder what you are Up above the world so high Like a diamond in the sky")
                """ RATE"""
                rate = speaker.getProperty('rate')  # getting details of current speaking rate
                speaker.setProperty('rate', 140)  # setting up new voice rate

                


            else:
                speak_2("please say it again boss")




if __name__ == "__main__":
    recognizer = cv2.face.LBPHFaceRecognizer_create()  # Local Binary Patterns Histograms
    recognizer.read('trainer/trainer.yml')  # load trained model
    cascadePath = "haarcascade_frontalface_default.xml"
    faceCascade = cv2.CascadeClassifier(cascadePath)  # initializing haar cascade for object detection approach

    font = cv2.FONT_HERSHEY_SIMPLEX  # denotes the font type

    id = 2  # number of persons you want to Recognize

    names = ['', 'charan', 'charan']  # names, leave first empty bcz counter starts from 0

    cam = cv2.VideoCapture(0, cv2.CAP_DSHOW)  # cv2.CAP_DSHOW to remove warning
    cam.set(3, 640)  # set video FrameWidht
    cam.set(4, 480)  # set video FrameHeight

    # Define min window size to be recognized as a face
    minW = 0.1 * cam.get(3)
    minH = 0.1 * cam.get(4)

    # flag = True

    while True:

        ret, img = cam.read()  # read the frames using the above created object

        converted_image = cv2.cvtColor(img,
                                       cv2.COLOR_BGR2GRAY)  # The function converts an input image from one color space to another

        faces = faceCascade.detectMultiScale(
            converted_image,
            scaleFactor=1.2,
            minNeighbors=5,
            minSize=(int(minW), int(minH)),
        )

        for (x, y, w, h) in faces:

            cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)  # used to draw a rectangle on any image

            id, accuracy = recognizer.predict(converted_image[y:y + h, x:x + w])  # to predict on every single image

            # Check if accuracy is less them 100 ==> "0" is perfect match
            if accuracy < 60:
                id = names[id]
                accuracy = "  {0}%".format(round(100 - accuracy))
                MainThread()

            else:
                id = "unknown"
                speak_2("you are not my boss get lost from here")
                accuracy = "  {0}%".format(round(100 - accuracy))
                sys.exit()

            cv2.putText(img, str(id), (x + 5, y - 5), font, 1, (255, 255, 255), 2)
            cv2.putText(img, str(accuracy), (x + 5, y + h - 5), font, 1, (255, 255, 0), 1)

        cv2.imshow('camera', img)

        k = cv2.waitKey(10) & 0xff  # Press 'ESC' for exiting video
        if k == 27:
            break

    # Do a bit of cleanup
    print("Thanks for using this program, have a good day.")
    cam.release()
    cv2.destroyAllWindows()

startExecution = MainThread()

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_jarvis()
        self.ui.setupUi(self)
        self.ui.pushButton.clicked.connect(self.startTask)
        self.ui.pushButton_2.clicked.connect(self.closeBaba)

    def closeBaba(self):
        self.close()
        speak_2("good bye boss")
        playsound("jarvis_disconnected.mp3")


    def startTask(self):
        self.ui.movie = QtGui.QMovie("f889323d87ae92dbd5da3b1193708dc3.gif")
        self.ui.label.setMovie(self.ui.movie)
        self.ui.movie.start()

        self.ui.movie = QtGui.QMovie("tenor.gif")
        self.ui.label_2.setMovie(self.ui.movie)
        self.ui.movie.start()
        startExecution.start()




app = QApplication(sys.argv)
jarvis = Main()
jarvis.show()
sys.exit(app.exec_())


