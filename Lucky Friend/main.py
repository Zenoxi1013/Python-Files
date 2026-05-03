from tkinter import *
import random 

root= Tk()
root.title("Lukcy friend Wheel")
root.geometry("500x500")

list1= ["Kavish", "Vian", "Jai", "Yug", "Prabhroop"]
label = Label(root, font=("Comic Sans", 25))
def random_number():
    random_no= random.randint(0,4)
    print(random_no)
    random_lucky_friend = list1[random_no]
    print("your lucky friend is " + random_lucky_friend)
    label["text"] = random_lucky_friend
    

btn1 = Button(root, text="Who is your lucky friend?", command=random_number)
btn1.place(relx=0.5, rely=0.5, anchor=CENTER)
label.place(relx=0.5, rely=0.2, anchor=CENTER)
root.mainloop()