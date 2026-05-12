import speech_recognition as sr
import pyttsx3

listener = sr.Recognizer()

speaker = pyttsx3.init()
""" RATE"""
rate = speaker.getProperty('rate')  # getting details of current speaking rate
speaker.setProperty('rate', 140)  # setting up new voice rate

"""VOICE"""
voices = speaker.getProperty('voices')  # getting details of current voice
# engine.setProperty('voice', voices[0].id)  #changing index, changes voices. o for male
speaker.setProperty('voice', voices[0].id)  # changing index, changes voices. 1 for female

va_name = 'jarvis'
def take_command():
    command = ''
    try:
        with sr.Microphone() as source:
            print("listening...")
            voice = listener.listen(source, timeout=2, phrase_time_limit=10)
            command = listener.recognize_google(voice)
            command = command.lower()
            print(command)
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


def passs(pass_inp):
    password = "super"
    passsssss = str(password)

    if passsssss == pass_inp:
        speak("access granted")
        import jarvis
    else:
        speak_2("wrong pasword good bye i will not run now")


if __name__ == "__main__":
    speak_2("this program is protected with a password")
    speak_2("kindly enter the password")
    cc = take_command()
    passs(cc)
