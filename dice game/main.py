from tkinter import*
import random
from PIL import ImageTk, Image
root=Tk()
root.title("Endless Dice Game")
root.geometry("600x400")
root.config(bg="yellow2")
img1=ImageTk.PhotoImage(Image.open("dice1.PNG"))
img2=ImageTk.PhotoImage(Image.open("dice2.PNG"))
img3=ImageTk.PhotoImage(Image.open("dice3.PNG"))
img4=ImageTk.PhotoImage(Image.open("dice4.PNG"))
img5=ImageTk.PhotoImage(Image.open("dice5.PNG"))
img6=ImageTk.PhotoImage(Image.open("dice6.PNG"))
img=ImageTk.PhotoImage(Image.open("dice.PNG"))

player1 = Label(root, text="Player 1", bg="royal blue", fg="white")
player1.place(relx=0.1,rely=0.3, anchor=CENTER)

player2 = Label(root, text="Player 2", bg="royal blue", fg="white")
player2.place(relx=0.9,rely=0.3, anchor=CENTER)

heading = Label(root, text="Dice Game", bg="dark orange", fg="white", font=("comic sans",15))
heading.place(relx=0.5,rely=0.2, anchor=CENTER)

player1_score_label = Label(root, bg="light blue", fg="grey",font=("comic sans",20))
player1_score_label.place(relx=0.1,rely=0.4, anchor=CENTER)

player2_score_label = Label(root, bg="light blue", fg="grey",font=("comic sans",20))
player2_score_label.place(relx=0.9,rely=0.4, anchor=CENTER)

random_dice_label = Label(root, bg="chocolate1", fg="brown", font=("comic sans",20))
random_dice_label.place(relx=0.5,rely=0.5, anchor=CENTER)

player1_score= 0
def player1():
    global player1_score
    random_no = random.randint(1,6)
    random_dice_label["text"]= "Player 1 Dice Random Number : "+ str(random_no)
    player1_score = player1_score +random_no
    player1_score_label["text"] = str(player1_score)

    if random_no == 1:
        player1_btn ["image"] = img1
    elif random_no == 2:
        player1_btn ["image"] = img2
    elif random_no == 3:
        player1_btn ["image"] = img3
    elif random_no == 4:
        player1_btn ["image"] = img4
    elif random_no == 5:
        player1_btn ["image"] = img5
    else:
        player1_btn ["image"] = img6

player1_btn= Button(root, image=img, command = player1)
player1_btn.place(relx=0.1, rely=0.6, anchor=CENTER)

player2_score= 0
def player2():
    global player2_score
    random_no_2 = random.randint(1,6)
    random_dice_label["text"]= "Player 2 Dice Random Number : "+ str(random_no_2)
    player2_score = player2_score +random_no_2
    player2_score_label["text"] = str(player2_score)

    if random_no_2 == 1:
        player2_btn ["image"] = img1
    elif random_no_2 == 2:
        player2_btn ["image"] = img2
    elif random_no_2 == 3:
        player2_btn ["image"] = img3
    elif random_no_2 == 4:
        player2_btn ["image"] = img4
    elif random_no_2 == 5:
        player2_btn ["image"] = img5
    else:
        player2_btn ["image"] = img6


player2_btn= Button(root,image=img,command =player2 )
player2_btn.place(relx=0.9, rely=0.6, anchor=CENTER)

root.mainloop()