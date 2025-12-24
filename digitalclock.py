from tkinter import *
from time import strftime

root = Tk()
root.title("Digital Clock")
root.geometry("400x200")
root.configure(bg="black")

def time():
    string = strftime('%H:%M:%S %p\n%d-%m-%Y')
    label.config(text=string)
    label.after(1000, time)

label = Label(
    root,
    font=("calibri", 40, "bold"),
    background="yellow",
    foreground="black"
)
label.pack(anchor="center", pady=40)

time()
root.mainloop()