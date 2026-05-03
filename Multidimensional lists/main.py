from tkinter import *
root= Tk()
root.title("Multidimensional Arrays")

root.geometry("500x500")
label= Label(root)
label_1= Label(root)
label_2= Label(root)

array_1d = ["John","James","Thomson"]
print(array_1d[0])

array_2d = [["john","A"], ["James","B"],["Thomson","C"]]
print(array_2d[1][0])

array_3d = [ [["john","A+","Excellent"], ["James","A","Good"],["Thomson","B","Nice"]] ]
print(array_3d[0][1][2])

def report():
    label["text"]= array_3d[0][1][0] + " got grade " + array_3d[0][1][1] + " and he is doing " +array_3d[0][1][2]
    
    label_1["text"]= array_3d[0][0][0] + " got grade " + array_3d[0][0][1] + " and he is doing " +array_3d[0][0][2]
    label_2["text"]= array_3d[0][2][0] + " got grade " + array_3d[0][2][1] + " and he is doing " +array_3d[0][2][2]

btn = Button(root, text="show report for All", command= report)
btn.place(relx=0.5, rely=0.4, anchor=CENTER)     
label.place(relx=0.5, rely=0.6, anchor=CENTER)   
label_1.place(relx=0.5, rely=0.5, anchor=CENTER)   
label_2.place(relx=0.5, rely=0.7, anchor=CENTER)     

root.mainloop()