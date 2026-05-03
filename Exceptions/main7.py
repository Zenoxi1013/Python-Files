from tkinter import *
from tkinter import messagebox 
root = Tk()
root.geometry("600x400")
list= ["Spider-Man","Iron-Man","SuperMan","Captain America"] 

dict = {"Joker":"DC",
        "Dr. Doom":"Marvel"}

try :
    print(list[3])
    print(dict["Flash"])
except IndexError :
    messagebox.showinfo("Error","this index is out of range")

except KeyError :
   messagebox.showinfo("Error","This Key is not in the dictionary")

print("Ihavenospaceslol")

root.mainloop()         
