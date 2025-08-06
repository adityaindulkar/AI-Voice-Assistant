import pyttsx3, sys
import speech_recognition as sr
import google.generativeai as genai
genai.configure(api_key='AIzaSyAAPSdw-L37Z6uonoWzEDdAnSz7Do770Eg')

engine = pyttsx3.init()
engine.say("Jarvis is ready")    #once the program starts running
engine.runAndWait()

def generatesolution(command):
    prompt = f"""
        {command}.
        keep your reply within 5-7 lines.
        """
    try:
        model = genai.GenerativeModel("models/gemini-1.5-flash")
        response = model.generate_content(prompt)
        engine.say(response.text)
        engine.runAndWait()
        return response.text.strip() if response.text else "No summary available."
    except Exception as e:
        print(f"[Gemini Error] {e}")  # Logs the actual reason in your Flask console
        return "Summary could not be generated."

# obtain audio from the microphone
r = sr.Recognizer()
    
while True: 
    with sr.Microphone() as source:
        print("Jarvis is listening...")
        audio = r.listen(source)    #gain audio from the mic
    try:
        print(r.recognize_google(audio))  #print what the user has said
    except sr.UnknownValueError:
        print("Google Speech Recognition could not understand audio")
        continue
    except sr.RequestError as e:
        print("Could not request results from Google Speech Recognition service; {0}".format(e))
        continue

    if(r.recognize_google(audio) == "Jarvis"):   #if the user says "JARVIS"
        engine.say("Yeah")
        engine.runAndWait()
        with sr.Microphone() as source:
            print("Jarvis is listening to your command...")
            audio = r.listen(source)   #listen to what the user is saying now
        try:
            command = r.recognize_google(audio)   #store the said thing by user in text form in the variable 'command'
            print(command)
            if (command == "stop"):
                sys.exit()
            generatesolution(command)
        except sr.UnknownValueError:
            print("Google Speech Recognition could not understand audio")
            continue
        except sr.RequestError as e:
            print("Could not request results from Google Speech Recognition service; {0}".format(e))
            continue

    elif (r.recognize_google(audio) != "Jarvis"):
        engine.say("I only respond to JARVIS")
        engine.runAndWait()
