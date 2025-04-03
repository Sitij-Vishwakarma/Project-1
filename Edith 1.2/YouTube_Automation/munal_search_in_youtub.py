import random
import pyautogui as vi
import webbrowser
import time
from jarvis_speak
from Jarvis_Speak.sepak import speak
from jarvis_dlg_dataset.dlg import yt_search,s1,s2


def youtube_search(text):
dlg = random.choice(yt_search)
speak(dlg)
webbrowser.open("https://www.youtube.com/")
time.sleep(2)
ui.press("/")
ui.write(text)
s12 random.choice(s1)
speak(s12)
time.sleep(0.5)
ui.press("enter")
s12 random.choice(s2)
speak(s12)
