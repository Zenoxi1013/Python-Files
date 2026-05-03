from tkinter import *
from PIL import ImageTk, Image
from tkinter import ttk

root = Tk()
root.title("Planet Encyclodia")
root.geometry("700x800")
root.config(bg ="Lightblue")

Mercury = ImageTk.PhotoImage(Image.open("mercury.jfif"))
Earth = ImageTk.PhotoImage(Image.open("earth.jfif"))
Venus = ImageTk.PhotoImage(Image.open("venus.jfif"))
Mars = ImageTk.PhotoImage(Image.open("mars.jfif"))
Jupiter = ImageTk.PhotoImage(Image.open("jupiter.jfif"))
Saturn = ImageTk.PhotoImage(Image.open("saturn.jpg"))
Neptune = ImageTk.PhotoImage(Image.open("neptune.jfif"))
Uranus = ImageTk.PhotoImage(Image.open("uranus.jfif"))


label_planet_Heading = Label(root, font =("Comic",25,"bold"),text="PLANET ENCYCLOPEDIA ",bg="lightblue")
label_planet = Label(root, text="Planet : ",bg="lightblue")
label_planet_name= Label(root,font =("comic",18,"bold"),bg="lightblue")
label_planet_image = Label(root,bg ="gold",highlightthickness=5,borderwidth=2,relief=GROOVE)
label_planet_gravity= Label(root,font =("comic",18,"bold"),bg="lightblue")
label_planet_info = Label(root,font =("comic",18,"bold"), bg ="lightblue",wraplength=500)

planets = ["Earth","Mercury","Venus","Mars","Saturn","Jupiter","Neptune","Uranus"]
selectedval = StringVar()
dropdown = ttk.Combobox(root, values = planets,textvariable=selectedval)

def PlanetInfo():
    planet =selectedval.get()
    if planet == "Mercury":
        label_planet_name["text"]= "Mercury"
        label_planet_image["image"]= Mercury
        label_planet_gravity["text"] = "Gravity : 3.7m/s² \n Radius : 2439.7 km"
        label_planet_info["text"] ="Mercury is the closest planet to the Sun. It is a small, rocky planet with no atmosphere. Because of this, it has very hot days and very cold nights. It moves quickly around the Sun. Mercury has no moons."
    elif    planet == "Earth":
        label_planet_name["text"]= "Earth"
        label_planet_image["image"]=Earth
        label_planet_gravity["text"] = "Gravity : 9.807m/s² \n Radius :6371 km"
        label_planet_info["text"] = "Earth is the only planet known to support life. It has water, air, and a suitable climate. About 70% of Earth is covered in water. It has one moon. Earth is home to millions of living species."

    elif    planet == "Venus":
        label_planet_name["text"]= "Venus"
        label_planet_image["image"]=Venus
        label_planet_gravity["text"] = "Gravity : 8.87m/s² \n Radius :6051.8 km"
        label_planet_info["text"] = "Venus is the hottest planet in the solar system. It has a thick atmosphere that traps heat. The planet spins in the opposite direction of most others. It is similar in size to Earth. Venus has no moons."

    elif    planet == "Mars":
        label_planet_name["text"]= "Mars"
        label_planet_image["image"]=Mars
        label_planet_gravity["text"] = "Gravity : 3.7 m/s² \n Radius :3,390 km"
        label_planet_info["text"] = "Mars is called the Red Planet because of its color. It has dusty land and very cold temperatures. The largest volcano, Olympus Mons, is found here. Mars has two small moons. Scientists study it for signs of life."


    elif    planet == "Jupiter":
        label_planet_name["text"]= "Jupiter"
        label_planet_image["image"]=Jupiter
        label_planet_gravity["text"] = "Gravity : 24.79 m/s² \n Radius :69,911 km"
        label_planet_info["text"] = "Jupiter is the largest planet in the solar system. It is made mostly of gas. It has a giant storm called the Great Red Spot. Jupiter has many moons. It has very strong gravity."


    elif    planet == "Saturn":
        label_planet_name["text"]= "Saturn"
        label_planet_image["image"]=Saturn
        label_planet_gravity["text"] = "Gravity : 10.44 m/s² \n Radius :58,232 km"
        label_planet_info["text"] = "Saturn is famous for its beautiful rings. These rings are made of ice and rock. It is a gas giant like Jupiter. Saturn has many moons, including Titan. It is very large but light for its size."

    elif    planet == "Uranus":
        label_planet_name["text"]= "Uranus"
        label_planet_image["image"]=Uranus
        label_planet_gravity["text"] = "Gravity : 8.69 m/s² \n Radius :25,362 km"
        label_planet_info["text"] = "Uranus is an ice giant with a blue-green color. This color comes from methane gas. It rotates on its side. This causes unusual seasons. Uranus is very cold."

    elif    planet == "Neptune":
        label_planet_name["text"]= "Neptune"
        label_planet_image["image"]=Neptune
        label_planet_gravity["text"] = "Gravity : 11.15 m/s² \n Radius :24,622 km"
        label_planet_info["text"] = "Neptune is the farthest planet from the Sun. It has very strong winds. It appears deep blue in color. Neptune is an ice giant. It is extremely cold and dark."

dropdown.place(relx = 0.5,rely= 0.1, anchor= CENTER)

btn = Button(root,text = "Show Planet Info",command= PlanetInfo,relief = SUNKEN)
btn.place(relx = 0.5,rely= 0.18, anchor= CENTER)    

label_planet.place(relx = 0.2,rely= 0.1, anchor= CENTER)

label_planet_name.place(relx = 0.5,rely= 0.25, anchor= CENTER)

label_planet_image.place(relx = 0.5,rely= 0.5, anchor= CENTER)

label_planet_gravity.place(relx = 0.5,rely= 0.72, anchor= CENTER)

label_planet_info.place(relx = 0.5,rely= 0.9, anchor= CENTER)

label_planet_Heading.place(relx = 0.5,rely= 0.03, anchor= CENTER)


root.mainloop()