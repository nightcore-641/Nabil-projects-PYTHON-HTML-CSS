import webbrowser
from tkinter import *


def open_link():
    link = URL.get()
    if link:
        webbrowser.open(link)

def open_youtube():
    webbrowser.open("https://www.youtube.com/channel/UCzgUc_EaBp2-u-zEvTC6P0g")
def open_instagram():
    webbrowser.open("https://www.instagram.com/swissbeatbox/?hl=ar")
def open_facebook():
    webbrowser.open("https://web.facebook.com/swissbeatbox/?_rdc=1&_rdr#")
def open_social_media():
   global youtube
   sm_frame = Tk()
   sm_frame.title("social media")
   sm_frame.geometry("300x300")
   title = Label(sm_frame,text="my social media",font="Helvetica 20 bold",fg="#0B6368")
   title.pack(pady=10)
   youtube = Button(sm_frame,text="Youtube",font="bold",padx=57,bg="#FF0000",command=open_youtube)
   youtube.pack()
   facebook = Button(sm_frame,text="Facebook",font="bold",padx=50,bg="#2F00FF",command=open_facebook)
   facebook.pack()
   instagram = Button(sm_frame,text="Instagram",font="bold",padx=49,bg="#D900FF",command=open_instagram)
   instagram.pack()
   sm_frame.mainloop()


nightcore = Tk()
nightcore.title("Web Browser")
nightcore.geometry("800x500")

title = Label(nightcore,text="Browser 🔎",font="Helvetica 40 bold",fg="#0B6368",bg="#00FFCC",padx=10,pady=10)
title.pack(pady=20)

note = Label(nightcore,text="Paste the website link here 👇",font=("Arial 15 normal"),fg="#0C0252")
note.pack(pady=40)


URL = Entry(nightcore,width="50",font="40")
URL.pack()

start = Button(nightcore,text=("OPEN !"),font="Arial 10 bold",padx=50,pady=5,fg="#1A7A74",command=open_link)
start.pack(pady=20)

social_media = Button(nightcore,text="🌐",font="20",command=open_social_media)
social_media.pack(side="left",anchor="s")


note2 = Label(nightcore,text=" ⬅️ My communication platforms (◠‿◠)",font="Arial 13 bold",foreground="#0080c0")
note2.pack(side="left",anchor="s",pady=10)





nightcore.mainloop()


