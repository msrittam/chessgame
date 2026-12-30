from tkinter import *
import random
from time import sleep
root=Tk()
root.resizable(width=False,height=False)
root.geometry("480x480")
root.configure(background="darkgreen")
pressed="d"
foodNumber=16
sleepRendering=300
continueGame=True
previousstring=[0]*16
string=previousstring.copy()
initialplaygroundflag=True
def change():
    global continueGame
    global previousstring
    global string
    previousstring=string.copy()
    copy=string.copy()
def main():
    change()
    newstring=""
    for itemvalues in string:
        newstring+=str(itemvalues)
    print(newstring)
    global initialplaygroundflag
    for indexvalues in range(len(string)):
        buttons=string[indexvalues]
        previousbuttons=previousstring[indexvalues]
        if buttons!=previousbuttons or initialplaygroundflag:pass
    initialplaygroundflag=False
root.mainloop()

