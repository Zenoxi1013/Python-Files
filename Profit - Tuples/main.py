from tkinter import *
import random 

root= Tk()
root.title("Lukcy friend Wheel")
root.geometry("500x500")

month= ("January", "Feburary", "March",   "April","May","June","July","August","September","October","Novemeber","Decemeber")

profits=(141937981573,9783289723,37437984,8290323282,134097978187,999999999999999,137940579301,6509750,732729039,27877891,35675675,6542454554)
lbl1=Label(root, text="Profit Records", font=("Comic Sans", 18,"bold" ),fg="Teal")
lblmax=Label(root, text="")
lblmin=Label(root, text="")

def mf():
    
    max_profit = max(profits)
    max_profit_index = profits.index(max_profit)
    print(max_profit_index)

    max_profit_month= month[max_profit_index]
    print("The maximum profit of " + str(max_profit) + " was recorded in the month of " + str(max_profit_month))
    lblmax["text"]="maximum_profit-" +str(max_profit) +" month: " + max_profit_month

def mnf():
    min_profit = min(profits)
    min_profit_index = profits.index(min_profit)
    print(min_profit_index)

    min_profit_month= month[min_profit_index]
    print("The mininum profit of " + str(min_profit) +  " was recorded in the month of " + str(min_profit_month))
    lblmin["text"]="minimum_profit-" +str(min_profit) +" month: " + min_profit_month

btn1 = Button(root, text="Minimum Profit", command=mnf)
btn2 = Button(root, text="Maximum Profit", command=mf)
lbl1.place(relx=0.5, rely=0.2, anchor=CENTER)
btn2.place(relx=0.5, rely=0.5, anchor=CENTER)
lblmax.place(relx=0.5, rely=0.6, anchor=CENTER)
btn1.place(relx=0.5, rely=0.7, anchor=CENTER)
lblmin.place(relx=0.5, rely=0.8, anchor=CENTER)

root.mainloop()