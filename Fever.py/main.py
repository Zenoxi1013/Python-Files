from tkinter import*
from tkinter import messagebox
root=Tk()
root.title("FEVER REPORT")
root.geometry("400x400")

question1_radioButton= StringVar(value="0")

Question1 = Label(root, text = "Do you have a headache and sour throat?")
Question1.pack()

question1_r1 = Radiobutton(root,text = "yes",variable=question1_radioButton,value="yes")
question1_r1.pack()

question1_r2 = Radiobutton(root,text = "no",variable=question1_radioButton,value="no")
question1_r2.pack()
#idk what to write#
question2_radioButton= StringVar(value="0")

Question2 = Label(root, text = "Is your body temp. high?")
Question2.pack()

question2_r1 = Radiobutton(root,text = "yes",variable=question2_radioButton,value="yes")
question2_r1.pack()

question2_r2 = Radiobutton(root,text = "no",variable=question2_radioButton,value="no")
question2_r2.pack()

#ab#cd#ef#g#
question3_radioButton= StringVar(value="0")

Question3 = Label(root, text = "Are there symptons of eye redness?")
Question3.pack()

question3_r1 = Radiobutton(root,text = "yes",variable=question3_radioButton,value="yes")
question3_r1.pack()

question3_r2 = Radiobutton(root,text = "no",variable=question3_radioButton,value="no")
question3_r2.pack()


def feverScore():
    score = 0
    if question1_radioButton.get()=="yes":
        score+= 20
        print(score)

    if question2_radioButton.get()=="yes":
        score+= 20
        print(score)
    if question3_radioButton.get()=="yes":
        score+= 20
        print(score)

    if score<= 20:
        messagebox.showinfo("Report","You dont need to visit a doctor.")    
    elif score> 20 and score<=40:
        messagebox.showinfo("Report","You might need to visit a doctor.")    
    else:
        messagebox.showinfo("Report","I REALLY advise u that YOU need to visit a doctor.")    
btn =Button(root,text ="Click ME!!!!!!",command =feverScore)
btn.pack()
root.mainloop()

        
    