from tkinter import*

root=Tk()
root.title("Ascii Convertor")

root.geometry("400x400")
root.configure(background='red')
enter_word = Entry(root)
enter_word.place(relx=0.5,rely=0.4,anchor=CENTER)

label = Label(root, text = "Name in Ascii : ", bg="lightblue", fg="black")
def asciiConverter():
    input_word = enter_word.get()
    label["text"]= " "
    for letter in input_word : 
      label["text"] += str(ord(letter)) + " "

btn=Button(root,text="Show name in Ascii",command=asciiConverter, bg="gold", fg="black")
btn.place(relx=0.5, rely=0.5, anchor=CENTER)

label.place(relx=0.5, rely=0.6, anchor=CENTER)

root.mainloop()