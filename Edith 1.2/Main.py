import random
from Head.Ear import*
from Head.Brain import*
from Function.Wish import wish
from Function.Welcome import Welcome
from Data.Dlg_Data.dlg import*


def Edith ():
    wish ()
    while True:
        text = listen ().lower ()
        text = text.replace ( "Edith", "Erith" ).replace ( "edith", "Erith" )

        if text in wake_key_word:
            Welcome ()

        elif text in bye_key_word:
            res_random = random.choice ( res_bye )
            speak ( res_random )
            break

        elif text.startswith ( ("Edith ", "buddy", "jar") ):
            print ( f"Command received: {text}" )  # Change this as per your logic

        else:
            pass