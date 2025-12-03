import speech_recognition as sr
import pyttsx3
import logging
import os
import datetime
import wikipedia
import webbrowser
import random
import subprocess


# Logging configuration
LOG_DIR = "logs"
LOG_FILE_NAME = "application.log"

os.makedirs(LOG_DIR, exist_ok=True)

log_path = os.path.join(LOG_DIR, LOG_FILE_NAME)

logging.basicConfig(
    filename=log_path,
    format="[ %(asctime)s ] %(name)s - %(levelname)s - %(message)s",
    level=logging.INFO
)



# Activating voice from our system
engine=pyttsx3.init("sapi5")
engine.setProperty('rate',160)
voices = engine.getProperty("voices")
engine.setProperty('voice',voices[1].id)

# This is speak function
def speak(text):
    """This function converts text to voice
    
    
    Args:
        text
    returns:
        voice
    """
    engine.say(text)
    engine.runAndWait()
    


# This function recognize the speech and convert it to text

def takeCommand():
    """This function takes command & recognize
    
    Returns:
        text as query
    """
    r= sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        r.pause_threshold = 1
        audio = r.listen(source)
        
    try:
        print("Recognizing...")
        query = r.recognize_google(audio,language='en-in')
        print(f"User said: {query}\n")
    
    except Exception as e:
        logging.info(e)
        print("Say that again please")
        return "None"
    
    return query
  
  
  
  
def greeting():
    hour = (datetime.datetime.now().hour)
    if hour >=0 and hour<=12:
        speak("Good Morning madam! How are you")
    elif hour>=12 and hour<=18:
        speak("Good Afternoon madam! How are you")
    else:
        speak("Good Evening madam! How are you")

    speak("I am Jarvisn. Please tell me how can i help you today")
    
    
greeting()    
while True:   
    query = takeCommand().lower()
    print(query)
    
    
    if "your name" in query:
        speak("My name is Jarvisn")
        logging.info("User asked for assistant's name.")
        
    elif "time" in query:
        strTime = datetime.datetime.now().strftime("%H:%M:%S")
        speak(f"madam the time is {strTime}")
    
    
    # small talk
    elif "how are you" in query:
        speak("I am functioning at full capacity sir!")
        logging.info("User asked about assistant's well-being.")

        
    elif "who made you" in query:
        speak("I was created by Mousumi madam!")
        logging.info("User asked about assistant's creator.")

        
        
    elif "tell me about Inception BD" in query:
        speak("Inception BD is very interesting online learning plateform")
        logging.info("User asked about openion.")

        
        
    elif "thank you" in query:
        speak("It's my pleasure madam. Always happy to help")
        logging.info("User expressed gratitude.")

        
        
    
    elif "open google" in query:
        speak("ok madam, please type here what do you want to you read")
        webbrowser.open("google.com")
        logging.info("User requested to open google")

        
    elif "open Linkedin"in query:
        speak("ok madam, Linkedin opening")
        webbrowser.open("linkedin.com")
        logging.info("User requested to open Linkedin")

        
    elif "open Github" in query:
        speak("ok madam,Github opening")
        webbrowser.open("github.com")
        logging.info("User requested to open Github")
        
    elif  "open facebook" in query:
        speak("ok madam,facebook opening")
        webbrowser.open("facebook.com")
        logging.info("User requested to open facebook")
        
        
        
    elif "exit" in query:
        speak("Thank you for your time sir.Have a great day ahead!")
        logging.info("User asked for current time.")
        exit()
    else:
        speak("I am sorry, I can't help you with that.")
        logging.info("User asked for an unsupported command.")
    
        
