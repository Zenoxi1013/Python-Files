from tkinter import *
root=Tk()
root.geometry("600x400")
root.configure(background='red')
root.title("Dictionary")

label_of_mutable=Label(root)
label_of_immutable=Label(root)
label_of_tkinter=Label(root)

dict = {"Mutable":'Values can be chaged just like a list',
        "Immutable":'Values can not be chaged just like a    tuple','Tkinter':"It is the GUI library of Python"}

print(type(dict))
print(dict["Mutable"])

def mutable():
    label_of_mutable["text"] = dict["Mutable"]
def immutable():
    label_of_immutable["text"] = dict["Immutable"]
def tkinter():
    label_of_tkinter["text"] = dict["Tkinter"]    
button_mutable = Button(root, text = "Menaing of Mutable",command=mutable) 
button_mutable.place(relx = 0.5, rely=0.2,anchor=CENTER)
label_of_mutable.place(relx=0.5, rely=0.3, anchor=CENTER)

button_immutable = Button(root, text = "Menaing of Immutable",command=immutable) 
button_immutable.place(relx = 0.5, rely=0.4,anchor=CENTER)
label_of_immutable.place(relx=0.5, rely=0.5, anchor=CENTER)

button_tkinter = Button(root, text = "Menaing of tkinter",command=tkinter) 
button_tkinter.place(relx = 0.5, rely=0.6,anchor=CENTER)
label_of_tkinter.place(relx=0.5, rely=0.7, anchor=CENTER)  

root.mainloop()