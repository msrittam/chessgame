from tkinter import *
import random
from time import sleep
root=Tk()
root.resizable(width=False,height=False)
root.geometry("640x640")
root.configure(background="darkgreen")
pressed="d"
foodNumber=16
sleepRendering=300
holdingplace=2
#now top we have white and down we have black players
previousstring=[9820,9822,9821,9819,9818,9821,9822,9820,
9823,9823,9823,9823,0,9823,9823,9823,
0,0,0,0,9823,0,0,0,
0,0,0,0,0,0,0,0,
0,0,0,0,0,0,0,0,
0,0,0,0,0,0,0,0,
9817,9817,9817,9817,9817,9817,9817,9817,
9814,9816,9815,9813,9812,9815,9816,9814]
coordinates=list()
colorplace=list()
counterforcolors2=1
for coordinate1 in range(0,640,80):
    counterforcolors=counterforcolors2
    for coordinate2 in range(0,640,80):
        coordinates.append(tuple((coordinate2,coordinate1)))
        if counterforcolors%2==0:colorplace.append("darkgreen")
        else:colorplace.append("green")
        counterforcolors+=1
    counterforcolors2+=1
string=previousstring.copy()
initialplaygroundflag=True
def change(indexvalues):
    global previousstring
    global string
    holdingplace=string[indexvalues]
def main():
    newstring=""
    for itemvalues in string:
        newstring+=str(itemvalues)
    print(newstring)
    global initialplaygroundflag
    for indexvalues in range(len(string)):
        buttons=string[indexvalues]
        previousbuttons=previousstring[indexvalues]
        if buttons!=previousbuttons or initialplaygroundflag:
            button=Button(root,text=chr(string[indexvalues]),relief="raised",bg=colorplace[indexvalues],font=("comic sans ms",50,"bold"),fg="white",command=lambda params=indexvalues:change(params)).place(x=coordinates[indexvalues][0],y=coordinates[indexvalues][1],height=80,width=80)
    initialplaygroundflag=False
main()
root.mainloop()