from tkinter import*                                                                                                               
root=Tk()

root.geometry("200x400")
root.title("Data Types!") 

show_result=Label(root)
def add():
    result= 1+99
    show_result["text"]=result

btn=Button(root,text="Add two small float numbers",command=add)
btn.pack()
show_result.pack()
root.mainloop()