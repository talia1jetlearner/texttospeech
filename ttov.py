from tkinter import*
from gtts import gTTS
from playsound import playsound
import os
window= Tk()
window.geometry("300x200")
window.title("Text to Voice")
def sound():
    language= "en"
    t= gTTS(text=enter.get(),lang=language,slow=False)
    t.save("audio.mp3")
    playsound("audio.mp3")

title= Label(window,text="Text to Voice",font= "Arial 10")
enter= Entry(window)
enter.insert(0,"")
submit= Button(window,text="SUBMIT",command= sound)
title.place(x=100,y=10)
enter.place(x=80,y=60)
submit.place(x=120,y=110)
window.mainloop()