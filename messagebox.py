from tkinter import *
from tkinter import messagebox
window=Tk()
window.title("messagebox")
window.geometry("500x500")
def display():
    messagebox.showwarning("WARNING","STOPP THIS COMPUTER HAS A VIRUS")
button=Button(text="Click me",command=display)
button.pack()
window.mainloop()