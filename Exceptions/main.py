from tkinter import *
root= Tk()
root.title("Geometry error")

try:
    root.geometry("600")
except : 
    print("Bad Geometry error, only one dimension passed in geometry instead of 2")

root.mainloop()