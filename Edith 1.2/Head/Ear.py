import threading
import time
import speech_recognition as sr
from colorama import Fore, init
from mtranslate import translate

# Colorama Initialization for Windows Support
init ( autoreset = True )

# Flag to control the listening thread
listening = True


# Function to Continuously Print Listening Status
def print_loop ():
    while listening:
        print ( Fore.LIGHTGREEN_EX + "I am Listening...", end = "\r", flush = True )
        time.sleep ( 0.9 )


# Function to Translate Hindi to English
def trans_hindi_to_english ( txt ):
    return translate ( txt, to_language = "en" )


# Speech Recognition Function
def listen ():
    global listening
    recognizer = sr.Recognizer ()

    # Lower energy threshold to detect even low volume voices
    recognizer.energy_threshold = 600
    recognizer.pause_threshold = 0.8  # Small pause handling

    with sr.Microphone () as source:
        recognizer.adjust_for_ambient_noise ( source, duration = 1 )  # Adjust mic sensitivity
        print ( Fore.LIGHTGREEN_EX + "Listening... Speak Now." )

        while listening:
            try:
                audio = recognizer.listen ( source, timeout = None )  # Wait indefinitely
                print ( Fore.LIGHTYELLOW_EX + "Got it! Recognizing..." )

                # Recognizing the speech
                recognizer_text = recognizer.recognize_google ( audio, language = "hi-IN" ).lower ()

                if recognizer_text:
                    translated_txt = trans_hindi_to_english ( recognizer_text )
                    print ( Fore.BLUE + "Mr. Sitij: " + translated_txt )
                else:
                    print ( Fore.RED + "No speech detected." )

            except sr.UnknownValueError:
                print ( Fore.RED + "Sorry, I couldn't understand. Try again..." )
                continue  # Continue listening

            except sr.RequestError:
                print ( Fore.RED + "Could not request results, check your internet connection." )

            except sr.WaitTimeoutError:
                print ( Fore.YELLOW + "No speech detected, retrying..." )


# Threading for Listening and Printing
listen_thread = threading.Thread ( target = listen, daemon = True )
print_thread = threading.Thread ( target = print_loop, daemon = True )

listen_thread.start ()
print_thread.start ()

# Run for a specific time or wait for user input to stop
try:
    while True:
        time.sleep ( 1 )
except KeyboardInterrupt:
    print ( Fore.RED + "\nStopping..." )
    listening = False
    listen_thread.join ()
    print_thread.join ()