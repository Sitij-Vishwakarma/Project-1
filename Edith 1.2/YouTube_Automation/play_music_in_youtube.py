import time
import pywhatkit as kt
from Head. Mouth import speak
import random
import pyautogui as vi
import webbrowser
from Data.dlg_data.dlg import *
from jarvis_dlg_dataset.dlg import playsong,playing_dlg


def play_music_on_youtube(text):
playdlg = random.choice (playsong)
speak(playdlg)
kt.playonyt(text)
time.sleep(3)
playdlg = random.choice (playing_dlg)
speak("playing.."+text)
ui.press("space")