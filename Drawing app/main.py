from tkinter import *
from PIL import ImageTk , Image  
root = Tk()
root.title("Working On Canvas Using Functions")
root.geometry("600x600")

color_label = Label(root,text = "Enter a colour:")
color_label.place(relx = 0.6, rely=0.9,anchor=CENTER)

input_box = Entry(root)
input_box.insert(0,"black")
input_box.place(relx = 0.8, rely=0.9,anchor=CENTER)

canvas = Canvas(root, width=590, height= 510, bg = "white",highlightbackground="lightgray")
canvas.pack()

img = Image.open ("pencil.png")
image = img.resize((50,70))
resized_image = ImageTk.PhotoImage(image)
my_image = canvas.create_image(50,50,image = resized_image)

direction = ""
oldx=50
oldy=50
newx=50
newy=50

def right_dir(event):
    global direction
    global oldx
    global oldy
    global newx
    global newy
    oldx = newx
    oldy = newy
    newx = newx+5
    direction = "right"
    draw(direction,oldx,oldy,newx,newy)

def left_dir(event):
    global direction
    global oldx
    global oldy
    global newx
    global newy
    oldx = newx
    oldy = newy
    newx = newx-5
    direction = "left"
    draw(direction,oldx,oldy,newx,newy)

def up_dir(event):
    global direction
    global oldx
    global oldy
    global newx
    global newy
    oldx = newx
    oldy = newy
    newy = newy-5
    direction = "up"
    draw(direction,oldx,oldy,newx,newy)

def down_dir(event):
    global direction
    global oldx
    global oldy
    global newx
    global newy
    oldx = newx
    oldy = newy
    newy = newy+5
    direction = "down"
    draw(direction,oldx,oldy,newx,newy)

def draw(direction,oldx,oldy,newx,newy):
    fill_color = input_box.get()
    line=canvas.create_line(oldx,oldy,newx,newy,width=3, fill=fill_color)



root.bind("<Right>",right_dir)
root.bind("<Left>",left_dir)
root.bind("<Up>",up_dir)
root.bind("<Down>",down_dir)



root.mainloop()