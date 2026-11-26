'''
Virtaul assistant --> make conversation,locate maps,greetings...

#TTS --> gTTS (Google text to Speech) --> pip install gTTS


import gtts
from gtts import gTTS
import playsound
#now we will give a text and convert to audio
text = "Hellooooo Python You Are Amazing"
g = gTTS(text)
#save as audio file (.mp3)
g.save("audio.mp3")
playsound.playsound('audio.mp3')

Day 38 28/09/26

#Let us make our VirtualAssistant to understand what we speak
#speechRecognition (STT) -->pip install SpeechRecognition
'''
import gtts
from gtts import gTTS
import playsound
import speech_recognition as sr
from time import ctime #it returns current time
import os
import uuid
import webbrowser
#first we will make our Virtual Assistant to understand what we speak
def listen():
    """SpeechRecognition"""
    #we will make our system to check the Microphone as source
    r = sr.Recognizer()
    with sr.Microphone() as source:
        print("Now you can start talking")
        audio = r.listen(source,phrase_time_limit = 5)
    #what ever we speak lets store in data
    data = ""
    #now we will give our Exception handling here to avoid any errors
    try:
        data =r.recognize_google(audio,language="en-US")
        print("You said:",data)
    except sr.UnknownValueError as e:
        print("Make sure to speak louder,so it can be heard")
    except sr.RequestError as e:
        print("request Failed,please check your internet connection")
    return data
    #text = gTTS(data)
    #text.save('new.mp3')
    #playsound.playsound('new.mp3')
#listen() #needs to have pyaudio -->pip install pyaudio

#We will create separate functions for responding back and virtual assistant
#actions

def respond(String):
    """Responding function to get audio saved and text is spoken back"""
    print(String)
    tts = gTTS(text=String)
    #now we want only text to be modified in the audio file
    tts.save("Speech.mp3")
    #we will use above audio file and modify the content in it
    filename = "Speech%s.mp3"%str(uuid.uuid4())
    tts.save(filename)
    playsound.playsound(filename)
    os.remove(filename)
#next we will make our virtualassistant to function

#Practice session

def va(data):
    """Now we will map our conditions"""
    if "hello" in data:
        listening = True
        respond("hey hai good to see you")
    elif "how are you" in data:
        listening = True
        respond("I am good hope you are well")
    elif "what are your plans" in data:
        listening = True
        respond("Emi leduuu python nerchukooo")
    elif "time" in data:
        listening = True
        respond(ctime())
    elif "open Google" in data:
        listening = True
        url = "https://www.google.com"
        webbrowser.open(url)
        print("success")
        respond("Done opened")
    elif "locate" in data:
        listening =True
        url = "https://www.google.com/maps/search/"
        #now write a logic to perform concatenation
        webbrowser.open(url+data.replace("locate",""))
        print("located")
        respond("Done maps opened")
    elif "stop talking" in data:
        listening = False
        respond("okay cool..kopadakuuu take care")
    try:
        return listening
    except UnboundLocalError:
        print("Mismatched speak correctly")
respond("hey madhu")
listening = True
while listening:
    data = listen()
    listening = va(data)
    data = listen()

