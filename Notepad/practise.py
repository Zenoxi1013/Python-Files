from tkinter import *

root=Tk()
root.geometry("500x250")

label_file_name = Label(root, text = "Name")
label_file_name.place(relx =0.3,rely= 0.1, anchor=CENTER)

input_file_name = Entry(root)
input_file_name.place(relx = 0.5,rely=0.1,anchor = CENTER)

my_text = Text(root, height=5,width =40)
my_text.place(relx = 0.5,rely=0.4,anchor = CENTER)

def clearInputField():
    input_file_name.delete(0,END)
def clearTextarea():
    my_text.delete(1.0,END)
def addData():
    input_file_name.insert(END,"myfile")

open_button= Button(root,text="Clear Input Field",command=clearInputField)
open_button.place(relx = 0.25,rely=0.7,anchor = CENTER)

save_button= Button(root,text="Save File",command=clearTextarea)
save_button.place(relx = 0.11,rely=0.03,anchor = CENTER)

exit_button= Button(root,text="exit file",command=)
exit_button.place(relx = 0.7,rely=0.7,anchor = CENTER)

root.mainloop()