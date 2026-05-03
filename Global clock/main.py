from tkinter import *
from PIL import Image, ImageTk
from datetime import datetime
import time
import pytz 

root = Tk()
root.title("GLOBAL CLOCK")
root.geometry("900x650")
root.configure(bg="#000000")

clock_image = ImageTk.PhotoImage(Image.open("clock.png"))

# Create main container frame
main_frame = Frame(root, bg="#000000", padx=20, pady=20)
main_frame.pack(expand=True, fill=BOTH)

# Header Section
header_frame = Frame(main_frame, bg="#000000", pady=10)
header_frame.pack(fill=X)

title_label = Label(header_frame, text="🌐 GLOBAL CLOCK 🌐",
                   font=("Courier", 24, "bold"), bg="#000000", fg="#FFFFFF")
title_label.pack()

subtitle_label = Label(header_frame, text="REAL-TIME GLOBAL TIME SYNCHRONIZATION",
                      font=("Courier", 10), bg="#000000", fg="#888888")
subtitle_label.pack(pady=(5,0))

# Divider
divider = Label(header_frame, text="═" * 70, font=("Courier", 8), bg="#000000", fg="#444444")
divider.pack(pady=(10,0))

# Content Frame
content_frame = Frame(main_frame, bg="#000000")
content_frame.pack(expand=True, fill=BOTH, pady=20)
#---------------INDIA SECTION----------------#
india_frame = Frame(content_frame, bg="#001111", relief="ridge", borderwidth=3,
                   highlightbackground="#00FFFF", highlightthickness=2, padx=15, pady=15)
india_frame.pack(side=LEFT, expand=True, fill=BOTH, padx=(0,10))

india_title = Label(india_frame, text="🇮🇳 INDIA", font=("Courier", 16, "bold"),
                   bg="#001111", fg="#00FFFF")
india_title.pack(pady=(0,10))

india_clock_container = Frame(india_frame, bg="#000000", relief="solid", borderwidth=2,
                            highlightbackground="#00FFFF", highlightthickness=1)
india_clock_container.pack(pady=(0,15))

india_clock_label = Label(india_clock_container, bg="#000000")
india_clock_label["image"] = clock_image
india_clock_label.pack(padx=10, pady=10)

india_time = Label(india_frame, text="[00:00:00]", font=("Courier", 18, "bold"),
                  bg="#001111", fg="#00FF00")
india_time.pack(pady=(0,5))

india_date = Label(india_frame, text="[2026-04-11]", font=("Courier", 10),
                  bg="#001111", fg="#00AA00")
india_date.pack(pady=(0,15))

india_btn = Button(india_frame, text="▶ ACTIVATE", command=lambda: obj_ind.time(),
                  font=("Courier", 12, "bold"), bg="#00FFFF", fg="#000000",
                  relief="flat", padx=20, pady=10, borderwidth=0,
                  activebackground="#00CCCC", activeforeground="#000000")
india_btn.pack()

#---------------USA SECTION----------------#
usa_frame = Frame(content_frame, bg="#110011", relief="ridge", borderwidth=3,
                 highlightbackground="#FF00FF", highlightthickness=2, padx=15, pady=15)
usa_frame.pack(side=RIGHT, expand=True, fill=BOTH, padx=(10,0))

usa_title = Label(usa_frame, text="🇺🇸 USA", font=("Courier", 16, "bold"),
                 bg="#110011", fg="#FF00FF")
usa_title.pack(pady=(0,10))

usa_clock_container = Frame(usa_frame, bg="#000000", relief="solid", borderwidth=2,
                           highlightbackground="#FF00FF", highlightthickness=1)
usa_clock_container.pack(pady=(0,15))

usa_clock_label = Label(usa_clock_container, bg="#000000")
usa_clock_label["image"] = clock_image
usa_clock_label.pack(padx=10, pady=10)

usa_time = Label(usa_frame, text="[00:00:00]", font=("Courier", 18, "bold"),
                bg="#110011", fg="#00FF00")
usa_time.pack(pady=(0,5))

usa_date = Label(usa_frame, text="[2026-04-11]", font=("Courier", 10),
                bg="#110011", fg="#00AA00")
usa_date.pack(pady=(0,15))

usa_btn = Button(usa_frame, text="▶ ACTIVATE", command=lambda: obj_usa.time(),
                font=("Courier", 12, "bold"), bg="#FF00FF", fg="#000000",
                relief="flat", padx=20, pady=10, borderwidth=0,
                activebackground="#CC00CC", activeforeground="#000000")
usa_btn.pack()



class India:
    def time(self):
        home = pytz.timezone("Asia/Kolkata")
        local_time = datetime.now(home)
        print(local_time)
        current_time = local_time.strftime("%H:%M:%S")
        print(current_time)