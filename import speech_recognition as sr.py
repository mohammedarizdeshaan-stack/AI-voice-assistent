import speech_recognition as sr
import pyttsx3

# Initialize the text-to-speech engine
engine = pyttsx3.init()

def speak(audio):
    """
    This function takes a string as input and speaks it aloud.
    """
    engine.say(audio)
    engine.runAndWait()

def get_command():
    """
    This function listens for a voice command and converts it to text.
    It returns the recognized text in lowercase.
    """
    recognizer = sr.Recognizer()
    with sr.Microphone() as source:
        print("Listening...")
        recognizer.pause_threshold = 1 # Allows for slight pauses in speech
        audio = recognizer.listen(source)

    try:
        print("Recognizing...")
        query = recognizer.recognize_google(audio, language='en-in')
        print(f"You said: {query}\n")

    except Exception as e:
        print("Sorry, I didn't get that. Could you please repeat?")
        return "None"
    return query

def main():
    """
    The main function that runs the assistant's loop.
    """
    speak("Hello, I am your personal assistant. How can I help you today?")
    
    while True:
        command = get_command().lower()
        
        # Check if the command is a valid string before processing
        if command == "none":
            continue # Skip the rest of the loop and listen again

        if "hello" in command:
            speak("Hello to you too!")

        elif "how are you" in command:
            speak("I'm doing great, thank you for asking!")

        elif "what is your name" in command:
            speak("My name is Jarvis, at your service.")

        elif "exit" in command or "bye" in command:
            speak("Goodbye! Have a nice day.")
            break

        else:
            speak("I'm sorry, I don't know how to handle that request yet.")

if __name__ == "__main__":
    main()