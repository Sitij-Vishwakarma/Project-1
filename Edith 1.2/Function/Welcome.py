from Data.Dlg_Data.dlg import Welcomedlg
from Head.Mouth import speak
import random

def Welcome():
    welcome_msg = random.choice(Welcomedlg)
    speak(welcome_msg)


Welcome()