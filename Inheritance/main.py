from tkinter import *

root = Tk()
root.title("Health Checkup")
root.geometry("700x670")
root.resizable(False, False)
root.configure(bg="#eff3fb")

header_font = ("Segoe UI", 20, "bold")
label_font = ("Segoe UI", 12)
entry_font = ("Segoe UI", 12)
button_font = ("Segoe UI", 13, "bold")

main_frame = Frame(root, bg="#eff3fb", padx=32, pady=28)
main_frame.pack(expand=True, fill="both")

title_label = Label(main_frame, text="Health Checkup", font=header_font, fg="#1f3b73", bg="#eff3fb")
title_label.pack(pady=(0, 12))

subtitle_label = Label(main_frame, text="Enter your details below to get a quick health summary using the wider layout.", font=label_font, fg="#4d5a72", bg="#eff3fb", wraplength=620, justify="center")
subtitle_label.pack(pady=(0, 18))

content_frame = Frame(main_frame, bg="#eff3fb")
content_frame.pack(expand=True, fill="both")
content_frame.grid_columnconfigure(0, weight=1)
content_frame.grid_columnconfigure(1, weight=1)

form_card = Frame(content_frame, bg="#ffffff", bd=1, relief="solid", padx=24, pady=24)
form_card.grid(row=0, column=0, sticky="nsew", padx=(0, 12), pady=(0, 12))

summary_card = Frame(content_frame, bg="#ffffff", bd=1, relief="solid", padx=24, pady=24)
summary_card.grid(row=0, column=1, sticky="nsew", padx=(12, 0), pady=(0, 12))

name_label = Label(form_card, text="Name", font=label_font, fg="#2a3b62", bg="#ffffff")
name_label.grid(row=0, column=0, sticky="w", pady=(0, 4))
input_box1 = Entry(form_card, width=36, font=entry_font, bd=1, relief="solid")
input_box1.grid(row=1, column=0, pady=(0, 16), sticky="w")

weight_label = Label(form_card, text="Weight (kg)", font=label_font, fg="#2a3b62", bg="#ffffff")
weight_label.grid(row=2, column=0, sticky="w", pady=(0, 4))
input_box2 = Entry(form_card, width=36, font=entry_font, bd=1, relief="solid")
input_box2.grid(row=3, column=0, pady=(0, 16), sticky="w")

height_label = Label(form_card, text="Height (m)", font=label_font, fg="#2a3b62", bg="#ffffff")
height_label.grid(row=4, column=0, sticky="w", pady=(0, 4))
input_box3 = Entry(form_card, width=36, font=entry_font, bd=1, relief="solid")
input_box3.grid(row=5, column=0, pady=(0, 16), sticky="w")

heart_rate_label = Label(form_card, text="Heart rate (bpm)", font=label_font, fg="#2a3b62", bg="#ffffff")
heart_rate_label.grid(row=6, column=0, sticky="w", pady=(0, 4))
input_box4 = Entry(form_card, width=36, font=entry_font, bd=1, relief="solid")
input_box4.grid(row=7, column=0, pady=(0, 20), sticky="w")

button = Button(form_card, text="Check Health", font=button_font, bg="#2f5c9d", fg="white", activebackground="#1f4679", activeforeground="white", bd=0, padx=18, pady=12, command=lambda: health())
button.grid(row=8, column=0, sticky="ew")

summary_title = Label(summary_card, text="Health Summary", font=("Segoe UI", 16, "bold"), fg="#1f3b73", bg="#ffffff")
summary_title.pack(anchor="w")

summary_hint = Label(summary_card, text="Your results will appear here after checking your health.", font=label_font, fg="#596178", bg="#ffffff", wraplength=280, justify="left")
summary_hint.pack(anchor="w", pady=(8, 20))

result_label = Label(summary_card, text="No results yet.", font=label_font, fg="#1f3b73", bg="#ffffff", justify="left", wraplength=280)
result_label.pack(anchor="w")

footer_note = Label(main_frame, text="Tip: Enter accurate measurements for the best assessment.", font=("Segoe UI", 10), fg="#5f6c83", bg="#eff3fb")
footer_note.pack(pady=(10, 0))

class StyledMessageBox(Toplevel):
    def __init__(self, parent, title, message, kind="info"):
        super().__init__(parent)
        self.title(title)
        self.configure(bg="#eff3fb")
        self.resizable(False, False)
        self.transient(parent)
        self.grab_set()
        self.attributes("-topmost", True)

        colors = {
            "info": ("#2f5c9d", "#eff3fb"),
            "warning": ("#d97706", "#fff7db"),
            "error": ("#c53030", "#ffe3e3"),
        }
        border_color, background = colors.get(kind, colors["info"])

        frame = Frame(self, bg=background, bd=2, relief="solid")
        frame.pack(fill="both", expand=True, padx=10, pady=10)

        title_label = Label(frame, text=title, font=("Segoe UI", 14, "bold"), fg="#1f3b73", bg=background)
        title_label.pack(anchor="w", padx=12, pady=(12, 4))

        message_label = Label(frame, text=message, font=("Segoe UI", 11), fg="#344054", bg=background, wraplength=360, justify="left")
        message_label.pack(anchor="w", padx=12, pady=(0, 18))

        button = Button(frame, text="OK", font=("Segoe UI", 11, "bold"), bg=border_color, fg="white", bd=0, activebackground="#1f4679", activeforeground="white", padx=14, pady=8, command=self.close)
        button.pack(pady=(0, 12))

        self.update_idletasks()
        x = parent.winfo_rootx() + (parent.winfo_width() - self.winfo_width()) // 2
        y = parent.winfo_rooty() + (parent.winfo_height() - self.winfo_height()) // 2
        self.geometry(f"+{x}+{y}")

    def close(self):
        self.grab_release()
        self.destroy()


def show_styled_message(parent, title, message, kind="info"):
    dialog = StyledMessageBox(parent, title, message, kind)
    parent.wait_window(dialog)

class Doctor:
    def BMI(self, weight, height):
        bmi = weight / (height ** 2)
        status = "healthy" if 18 < bmi < 25 else "not healthy"
        return bmi, status

    def heart_rate(self, heart_rates):
        is_normal = 60 < heart_rates < 100
        status = "normal" if is_normal else "not normal"
        return is_normal, status


class Patient(Doctor):
    def __init__(self, name, weight, height, heart_rates):
        self.patient_name = name
        self.patient_weight = weight
        self.patient_height = height
        self.patient_heart_rates = heart_rates

    def health_check(self):
        bmi_value, bmi_status = self.BMI(self.patient_weight, self.patient_height)
        _, hr_status = self.heart_rate(self.patient_heart_rates)
        return bmi_value, bmi_status, hr_status


def health():
    name = input_box1.get().strip()
    if not name:
        show_styled_message(root, "Missing input", "Please enter your name.", kind="warning")
        return

    try:
        weight = float(input_box2.get())
        height = float(input_box3.get())
        heart_rates = int(input_box4.get())
    except ValueError:
        show_styled_message(root, "Invalid input", "Please enter valid numbers for weight, height, and heart rate.", kind="error")
        return

    if weight <= 0 or height <= 0 or heart_rates <= 0:
        show_styled_message(root, "Invalid input", "All values must be positive numbers.", kind="error")
        return

    patient = Patient(name, weight, height, heart_rates)
    bmi_value, bmi_status, hr_status = patient.health_check()

    summary = (
        f"Patient: {name}\n"
        f"BMI: {bmi_value:.1f} — {bmi_status}\n"
        f"Heart rate: {heart_rates} bpm — {hr_status}"
    )
    result_label.config(text=summary)
    show_styled_message(root, "Health Summary", summary, kind="info")

root.mainloop()
