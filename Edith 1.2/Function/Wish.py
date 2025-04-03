from datetime import datetime, date
from Head.Mouth import speak
from Data.Dlg_Data.dlg import Good_Morningdlg, Good_Afternoondlg, Good_Eveningdlg, Good_Nightdlg
from Function.Welcome import Welcome
import random

# Get current date
today = date.today ()
formatted_date = today.strftime ( "%d %b %Y" )


# Function to give a time-based greeting
def wish ():
    Welcome ()

    nowx = datetime.now ()
    current_hour = nowx.hour

    if 5 <= current_hour < 12:
        gd_dlg = random.choice ( Good_Morningdlg )
    elif 12 <= current_hour < 17:
        gd_dlg = random.choice ( Good_Afternoondlg )
    elif 17 <= current_hour < 21:
        gd_dlg = random.choice ( Good_Eveningdlg )
    else:
        gd_dlg = random.choice ( Good_Nightdlg )

    speak ( gd_dlg )


#Call the function
wish ()