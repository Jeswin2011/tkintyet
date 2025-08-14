from tkinter import *
window=Tk()
window.title("keypress&button press")
window.geometry("200x200")
def handlerpress(event):
    print(event.char)
window.bind("<Key>",handlerpress)

button=Button(text="Click me")
button.pack()
def buttonpress(event):
    print("The button has been presses")
window.bind("<Button-1>",buttonpress)

window.mainloop()