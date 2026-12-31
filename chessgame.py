from tkinter import *
import random
from time import sleep
from geminiservices import geminiresponse
root=Tk()
root.resizable(width=False,height=False)
root.geometry("640x640")
root.configure(background="darkgreen")
pressed="d"
foodNumber=16
sleepRendering=300
holdingplace=None
holdingtime=False
#now top we have white and down we have black players
previousstring=[9820,9822,9821,9819,9818,9821,9822,9820,
9823,9823,9823,9823,0,9823,9823,9823,
0,0,0,0,9823,0,0,0,
0,0,0,0,0,0,0,0,
0,0,0,0,0,0,0,0,
0,0,0,0,0,0,0,0,
9817,9817,9817,9817,9817,9817,9817,9817,
9814,9816,9815,9813,9812,9815,9816,9814]
blackemojis=[9817,9814,9816,9815,9813,9812,9815,9816,9814]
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
def block():
    for indexvalues2 in range(len(string)):
        button=Label(root,text=chr(string[indexvalues2]),relief="raised",bg="gray",font=("comic sans ms",50,"bold"),fg="white").place(x=coordinates[indexvalues2][0],y=coordinates[indexvalues2][1],height=80,width=80)
        #root is not rendering until full function body completes execution in tkinter
def change(indexvalues):
    global previousstring
    global string
    global holdingplace
    global holdingtime
    previousstring=string.copy()
    if holdingplace==None and string[indexvalues]!=0 and string[indexvalues] in blackemojis and holdingtime==False:
        #means also checking player has not clicked blank playground 
        #and also checking for moving only black emojis
        #and checking holdingtime==false means when holding time becomes true moves will not happen 
        holdingplace=indexvalues
    elif holdingplace!=None and holdingtime==False and string[indexvalues] not in blackemojis:
        #this condition will move the position
        #and also added condition for not killing blacks
        temporaryplace=string[holdingplace]
        string[holdingplace]=0
        string[indexvalues]=temporaryplace
        if indexvalues!=holdingplace:
            #here we will ask from gemini
            holdingtime=True
            block()
            #these holdingtime is not working actually beacause keeping sleep 
            #and simultaneously making some move is making software hang
            try:string=geminiresponse(previousstring,string).copy()
            except:pass
        holdingplace=None
    elif holdingplace!=None and holdingtime==False and string[indexvalues] in blackemojis:
        holdingplace=None#means here canceling the holdingplace incase killing the blackemojis
        #that means we again should hold place for new emojis
    main()
def main():
    newstring=""
    for itemvalues in string:
        newstring+=str(itemvalues)
    print(newstring)
    global initialplaygroundflag
    global holdingtime
    for indexvalues in range(len(string)):
        buttons=string[indexvalues]
        previousbuttons=previousstring[indexvalues]
        if buttons!=previousbuttons or initialplaygroundflag or indexvalues==holdingplace or holdingtime:
            newcolor=colorplace[indexvalues]
            button=Button(root,text=chr(string[indexvalues]),relief="raised",bg=newcolor,font=("comic sans ms",50,"bold"),fg="white",command=lambda params=indexvalues:change(params)).place(x=coordinates[indexvalues][0],y=coordinates[indexvalues][1],height=80,width=80)
            #root is not rendering until full function body completes execution in tkinter
    initialplaygroundflag=False
    holdingtime=False
main()
root.mainloop()