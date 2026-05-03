from tkinter import *
import speedtest
from tkinter import messagebox

root = Tk()
root.title("⚡ Cyber Speed Test ⚡")
root.geometry("600x450")
root.config(bg="#0a0e27")
root.resizable(False, False)

# Futuristic title with neon glow effect
title_frame = Frame(root, bg="#0a0e27")
title_frame.place(relx=0.5, rely=0.08, anchor=CENTER)

label = Label(title_frame, text="⚡ CYBER SPEED TEST ⚡", 
              font=("Arial", 28, "bold"), 
              fg="#00ff88", bg="#0a0e27",
              padx=10, pady=10)
label.pack()

# Subtitle
subtitle = Label(root, text="Real-time Network Performance Analysis", 
                 font=("Arial", 10, "italic"),
                 fg="#00ccff", bg="#0a0e27")
subtitle.place(relx=0.5, rely=0.13, anchor=CENTER)

# Download speed frame with neon border effect
download_frame = Frame(root, bg="#1a1f3a", highlightbackground="#00ff88", highlightthickness=2)
download_frame.place(relx=0.25, rely=0.35, anchor=CENTER, width=200, height=120)

label_download = Label(download_frame, text="⬇ DOWNLOAD", 
                      font=("Arial", 12, "bold"),
                      fg="#00ff88", bg="#1a1f3a")
label_download.pack(pady=(10, 5))

label_download_speed = Label(download_frame, text="-- Mbps", 
                            font=("Arial", 24, "bold"),
                            fg="#00ffff", bg="#1a1f3a")
label_download_speed.pack(pady=10)

# Upload speed frame with neon border effect
upload_frame = Frame(root, bg="#1a1f3a", highlightbackground="#ff00ff", highlightthickness=2)
upload_frame.place(relx=0.75, rely=0.35, anchor=CENTER, width=200, height=120)

label_upload = Label(upload_frame, text="⬆ UPLOAD", 
                    font=("Arial", 12, "bold"),
                    fg="#ff00ff", bg="#1a1f3a")
label_upload.pack(pady=(10, 5))

label_upload_speed = Label(upload_frame, text="-- Mbps", 
                          font=("Arial", 24, "bold"),
                          fg="#ff00aa", bg="#1a1f3a")
label_upload_speed.pack(pady=10)

# Status label
status_label = Label(root, text="Ready to test", 
                    font=("Arial", 11),
                    fg="#00ccff", bg="#0a0e27")
status_label.place(relx=0.5, rely=0.7, anchor=CENTER)

def speed_test():
    status_label.config(text="🔄 Testing in progress... Please wait", fg="#ffaa00")
    root.update()
    
    try:
        st = speedtest.Speedtest()
        
        status_label.config(text="📡 Measuring download speed...", fg="#ffaa00")
        root.update()
        download_speed = round(st.download() / 1000000, 2)
        label_download_speed['text'] = str(download_speed) + " Mbps"
        label_download_speed.config(fg="#00ffff")
        
        status_label.config(text="📡 Measuring upload speed...", fg="#ffaa00")
        root.update()
        upload_speed = round(st.upload() / 1000000, 2)
        label_upload_speed['text'] = str(upload_speed) + " Mbps"
        label_upload_speed.config(fg="#ff00aa")
        
        status_label.config(text="✓ Test complete!", fg="#00ff88")
    except Exception as e:
        status_label.config(text="✗ Error: Connection failed", fg="#ff0055")

# Futuristic button with neon styling
btn_doctor = Button(root, text="▶ START TEST ▶", 
                   command=speed_test, 
                   bg="#00ff88", 
                   fg="#0a0e27",
                   relief=FLAT, 
                   padx=30, 
                   pady=12,
                   font=("Arial", 12, "bold"),
                   cursor="hand2",
                   activebackground="#00ffaa",
                   activeforeground="#0a0e27")
btn_doctor.place(relx=0.5, rely=0.82, anchor=CENTER)

# Footer
footer = Label(root, text="Future-ready network diagnostics", 
              font=("Arial", 8),
              fg="#666699", bg="#0a0e27")
footer.place(relx=0.5, rely=0.95, anchor=CENTER)

root.mainloop()
