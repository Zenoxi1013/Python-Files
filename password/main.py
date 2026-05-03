from tkinter import *
import random
root= Tk()
root.title("Password generator")
root.geometry("400x400")
label= Label(root)

array_3d = [[['1','2','3','4','5','6'],["Head","Tail"],["A","B","C","D","E","F","G","H"],["a","b","c","d","e","f","g","h"],["spiderman","superman","ironamn","batman","thor","hulk"]]]
print(array_3d [0][2][3])

def new_password():
    random_no_1= random.randint(0, 5)
    random_no_2= random.randint(0, 1)
    random_no_3= random.randint(0, 7)
    random_no_4= random.randint(0, 7)
    random_no_5= random.randint(0, 5)
    letter1=str(array_3d[0][0][random_no_1])
    letter2=str(array_3d[0][1][random_no_2])
    letter3=str(array_3d[0][2][random_no_3])
    letter4=str(array_3d[0][3][random_no_4])
    letter5=str(array_3d[0][4][random_no_5])
    paswd = letter1+letter2+letter3+letter4+letter5
    label["text"] = letter1 + ""+letter5+ ""+letter2+ ""+letter4+ ""+letter3
    print(paswd)

btn= Button(root,text="New Password", command= new_password)
btn.place(relx= 0.5, rely=0.5, anchor=CENTER)

label.place(relx= 0.5, rely=0.6, anchor=CENTER)

root.mainloop()