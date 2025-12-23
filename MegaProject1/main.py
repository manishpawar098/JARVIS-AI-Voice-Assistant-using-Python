import speech_recognition as sr 
import webbrowser
import pyttsx3
import pyaudio
import musicLibrary
import requests 
from groq import Groq

recognizer = sr.Recognizer()
engine = pyttsx3.init()
newsapi = "https://newsdata.io/api/1/sources?country=IN&apikey=pub_1eaef806e31749b9b3a36db3bdcded83"


def speak(text):
    engine.say(text)
    engine.runAndWait()


def aiprocess(command):
    client = Groq(api_key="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")


    chat = client.chat.completions.create(
        model="llama-3.1-70b-versatile",
        messages=[
            {"role": "system", "content": "You are Jarvis, an intelligent helpful assistant."},
            {"role": "user", "content": command},
        ]
    )
    return chat.completion.choices[0].message.content



def processCommand(c):

    if "open google" in c.lower():
        webbrowser.open("https://www.google.com")
        speak("Opening Google...")
    elif "open facebook" in c.lower():
        webbrowser.open("https://www.facebook.com")
        speak("Opening Facebook...")
    elif "open youtube" in c.lower():
        webbrowser.open("https://www.youtube.com")
        speak("Opening Youtube...")
    elif "open linkedin" in c.lower():
        webbrowser.open("https://www.linkedin.com")
        speak("Opening Linkedin...")


    elif c.lower().startswith("play"):
        song = c.lower().split(" ")[1]
        link =  musicLibrary.music[song]
        webbrowser.open(link)


    elif "news" in c.lower():
        r = requests.get(f"https://newsapi.org/v2/top-headlines?country=in&apikey={newsapi}")
        if r.status_code == 200:
            data = r.json()

            articles = data.get("articles",[])

            for article in articles:
                speak(article['title'])  

    else:
        output=aiprocess(c)
        speak(output)

if __name__ == "__main__":
    speak("initializing jarvis.... ")

    while True:

        r = sr.Recognizer()
    
        print("recognizing.....")

        try:
            with sr.Microphone() as source:
                print("Listening....")
                recognizer.adjust_for_ambient_noise(source, duration=0.5)
                audio = r.listen(source,timeout = 3,phrase_time_limit=2)

            word = recognizer.recognize_google(audio).lower()
            
            if (word.lower() == "jarvis"):
                speak("ya")
                with sr.Microphone() as source:
                    print("jarvis active.... ")
                    recognizer.adjust_for_ambient_noise(source, duration=0.5)
                    audio = r.listen(source, timeout=5)
                    
                    command = recognizer.recognize_google(audio)

                    processCommand(command)

        except Exception as e:
            print("error; {0}".format(e))


