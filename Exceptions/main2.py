from tkinter import *
from tkinter import messagebox
root= Tk()
root.geometry("600x400")
input_box = Entry(root)
root.title("Adittion")
input_box.pack()

def addition():
    number = 5
    get_input = input_box.get()

    try:
        print(number + get_input)
    except(TypeError):
        messagebox.showinfo("Error","Can't add 2 different data types : String and integer")

button=Button(root, text = "addition", command=addition)
button.pack()
root.mainloop()            