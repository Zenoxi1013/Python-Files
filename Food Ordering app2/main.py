from tkinter import *
from tkinter import ttk
from PIL import ImageTk, Image

class SubwayStyleOrderingApp:
    def __init__(self, root):
        self.root = root
        self.root.geometry("800x600")
        self.root.resizable(True, True)
        self.root.title("Subway-Style Food Ordering")
        self.root.configure(bg="#009639")  # Subway green background

        # Load images
        try:
            self.burger_image = ImageTk.PhotoImage(Image.open("burgerImage.png").resize((150, 150)))
            self.coffee_image = ImageTk.PhotoImage(Image.open("Americano.png").resize((150, 150)))
        except:
            self.burger_image = None
            self.coffee_image = None

        # Title
        self.title_label = Label(root, text="Welcome to Subway-Style Ordering", font=("Fredoka One", 24, "bold"), bg="#009639", fg="white")
        self.title_label.pack(pady=10)

        # Main frame with scrollbar
        self.main_frame = Frame(root, bg="#009639")
        self.main_frame.pack(expand=True, fill=BOTH, padx=20, pady=20)

        # Canvas and scrollbar
        self.canvas = Canvas(self.main_frame, bg="#009639", highlightthickness=0)
        self.scrollbar = Scrollbar(self.main_frame, orient="vertical", command=self.canvas.yview)
        self.scrollable_frame = Frame(self.canvas, bg="#009639")

        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: self.canvas.configure(scrollregion=self.canvas.bbox("all"))
        )

        self.canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        self.canvas.configure(yscrollcommand=self.scrollbar.set)

        self.canvas.pack(side="left", fill="both", expand=True)
        self.scrollbar.pack(side="right", fill="y")

        # Bind mousewheel to canvas
        self.canvas.bind_all("<MouseWheel>", self._on_mousewheel)

        # Now place content in scrollable_frame instead of main_frame

        # Step 1: Choose Main Item
        self.step1_frame = Frame(self.scrollable_frame, bg="white", relief="raised", bd=2)
        self.step1_frame.pack(pady=10, fill=X)

        self.step1_label = Label(self.step1_frame, text="Step 1: Choose Your Main Item", font=("Fredoka One", 16, "bold"), bg="white", fg="#009639")
        self.step1_label.pack(pady=5)

        self.main_item_var = StringVar()
        self.burger_radio = Radiobutton(self.step1_frame, text="Burger", variable=self.main_item_var, value="burger",
                                        font=("Fredoka One", 12), bg="white", command=self.update_step2)
        self.burger_radio.pack(side=LEFT, padx=20)
        if self.burger_image:
            self.burger_img_label = Label(self.step1_frame, image=self.burger_image, bg="white")
            self.burger_img_label.pack(side=LEFT, padx=10)

        self.coffee_radio = Radiobutton(self.step1_frame, text="Iced Americano", variable=self.main_item_var, value="iced_americano",
                                        font=("Fredoka One", 12), bg="white", command=self.update_step2)
        self.coffee_radio.pack(side=LEFT, padx=20)
        if self.coffee_image:
            self.coffee_img_label = Label(self.step1_frame, image=self.coffee_image, bg="white")
            self.coffee_img_label.pack(side=LEFT, padx=10)

        # Step 2: Customize
        self.step2_frame = Frame(self.scrollable_frame, bg="white", relief="raised", bd=2)
        self.step2_frame.pack(pady=10, fill=X)

        self.step2_label = Label(self.step2_frame, text="Step 2: Customize Your Order", font=("Fredoka One", 16, "bold"), bg="white", fg="#009639")
        self.step2_label.pack(pady=5)

        self.custom_frame = Frame(self.step2_frame, bg="white")
        self.custom_frame.pack()

        # Will be populated based on selection

        # Step 3: Total
        self.step3_frame = Frame(self.scrollable_frame, bg="white", relief="raised", bd=2)
        self.step3_frame.pack(pady=10, fill=X)

        self.total_label = Label(self.step3_frame, text="Total: 0 INR", font=("Fredoka One", 18, "bold"), bg="white", fg="#FFD100")
        self.total_label.pack(pady=10)

        self.order_button = Button(self.step3_frame, text="Place Order", font=("Fredoka One", 14, "bold"), bg="#FFD100", fg="#009639", command=self.place_order)
        self.order_button.pack(pady=5)

        # Initialize
        self.custom_options = {}
        self.prices = {"base": {"burger": 200, "iced_americano": 150}}

    def update_step2(self):
        # Clear previous custom options
        for widget in self.custom_frame.winfo_children():
            widget.destroy()

        main_item = self.main_item_var.get()
        if main_item == "burger":
            self.create_burger_options()
        elif main_item == "iced_americano":
            self.create_coffee_options()
        self.calculate_total()

    def create_burger_options(self):
        # Bread
        bread_label = Label(self.custom_frame, text="Choose Bread:", font=("Fredoka One", 12, "bold"), bg="white")
        bread_label.grid(row=0, column=0, sticky=W, pady=5)
        self.bread_var = StringVar(value="Regular Bun")
        bread_options = ["Regular Bun", "Lettuce Wrap", "Whole Wheat"]
        bread_menu = OptionMenu(self.custom_frame, self.bread_var, *bread_options, command=self.calculate_total)
        bread_menu.config(font=("Fredoka One", 10))
        bread_menu.grid(row=0, column=1, pady=5)

        # Patty
        patty_label = Label(self.custom_frame, text="Choose Patty:", font=("Fredoka One", 12, "bold"), bg="white")
        patty_label.grid(row=1, column=0, sticky=W, pady=5)
        self.patty_var = StringVar(value="Beef")
        patty_options = ["Beef", "Chicken", "Veggie"]
        patty_menu = OptionMenu(self.custom_frame, self.patty_var, *patty_options, command=self.calculate_total)
        patty_menu.config(font=("Fredoka One", 10))
        patty_menu.grid(row=1, column=1, pady=5)

        # Veggies
        veggies_label = Label(self.custom_frame, text="Veggies:", font=("Fredoka One", 12, "bold"), bg="white")
        veggies_label.grid(row=2, column=0, sticky=W, pady=5)
        self.veggies_frame = Frame(self.custom_frame, bg="white")
        self.veggies_frame.grid(row=2, column=1, sticky=W)
        self.veggie_vars = {}
        veggies = ["Lettuce", "Tomato", "Onion", "Pickles"]
        for i, veg in enumerate(veggies):
            var = BooleanVar()
            self.veggie_vars[veg] = var
            Checkbutton(self.veggies_frame, text=veg, variable=var, bg="white", font=("Fredoka One", 10), command=self.calculate_total).grid(row=0, column=i, padx=5)

        # Sauces
        sauces_label = Label(self.custom_frame, text="Sauces:", font=("Fredoka One", 12, "bold"), bg="white")
        sauces_label.grid(row=3, column=0, sticky=W, pady=5)
        self.sauces_frame = Frame(self.custom_frame, bg="white")
        self.sauces_frame.grid(row=3, column=1, sticky=W)
        self.sauce_vars = {}
        sauces = ["Ketchup", "Mayo", "Mustard"]
        for i, sauce in enumerate(sauces):
            var = BooleanVar()
            self.sauce_vars[sauce] = var
            Checkbutton(self.sauces_frame, text=sauce, variable=var, bg="white", font=("Fredoka One", 10), command=self.calculate_total).grid(row=0, column=i, padx=5)

        # Add-ons
        addons_label = Label(self.custom_frame, text="Add-Ons:", font=("Fredoka One", 12, "bold"), bg="white")
        addons_label.grid(row=4, column=0, sticky=W, pady=5)
        self.addons_frame = Frame(self.custom_frame, bg="white")
        self.addons_frame.grid(row=4, column=1, sticky=W)
        self.addon_vars = {}
        addons = ["Extra Cheese", "Jalapenos", "Bacon"]
        for i, addon in enumerate(addons):
            var = BooleanVar()
            self.addon_vars[addon] = var
            Checkbutton(self.addons_frame, text=addon, variable=var, bg="white", font=("Fredoka One", 10), command=self.calculate_total).grid(row=0, column=i, padx=5)

    def create_coffee_options(self):
        # Size
        size_label = Label(self.custom_frame, text="Choose Size:", font=("Fredoka One", 12, "bold"), bg="white")
        size_label.grid(row=0, column=0, sticky=W, pady=5)
        self.size_var = StringVar(value="Medium")
        size_options = ["Small", "Medium", "Large"]
        size_menu = OptionMenu(self.custom_frame, self.size_var, *size_options, command=self.calculate_total)
        size_menu.config(font=("Fredoka One", 10))
        size_menu.grid(row=0, column=1, pady=5)

        # Flavors
        flavors_label = Label(self.custom_frame, text="Flavors:", font=("Fredoka One", 12, "bold"), bg="white")
        flavors_label.grid(row=1, column=0, sticky=W, pady=5)
        self.flavors_frame = Frame(self.custom_frame, bg="white")
        self.flavors_frame.grid(row=1, column=1, sticky=W)
        self.flavor_vars = {}
        flavors = ["Chocolate", "Caramel", "Vanilla"]
        for i, flavor in enumerate(flavors):
            var = BooleanVar()
            self.flavor_vars[flavor] = var
            Checkbutton(self.flavors_frame, text=flavor, variable=var, bg="white", font=("Fredoka One", 10), command=self.calculate_total).grid(row=0, column=i, padx=5)

        # Milk
        milk_label = Label(self.custom_frame, text="Add Milk:", font=("Fredoka One", 12, "bold"), bg="white")
        milk_label.grid(row=2, column=0, sticky=W, pady=5)
        self.milk_var = BooleanVar()
        milk_check = Checkbutton(self.custom_frame, text="Yes", variable=self.milk_var, bg="white", font=("Fredoka One", 10), command=self.calculate_total)
        milk_check.grid(row=2, column=1, sticky=W, pady=5)

    def calculate_total(self, *args):
        main_item = self.main_item_var.get()
        if not main_item:
            self.total_label.config(text="Total: 0 INR")
            return

        total = self.prices["base"][main_item]

        if main_item == "burger":
            # Add costs for options
            if self.bread_var.get() == "Whole Wheat":
                total += 20
            if self.patty_var.get() == "Chicken":
                total += 30
            elif self.patty_var.get() == "Veggie":
                total += 10
            for addon in self.addon_vars:
                if self.addon_vars[addon].get():
                    total += 50  # Assume 50 INR each
        elif main_item == "iced_americano":
            if self.size_var.get() == "Large":
                total += 50
            elif self.size_var.get() == "Small":
                total -= 20
            for flavor in self.flavor_vars:
                if self.flavor_vars[flavor].get():
                    total += 30
            if self.milk_var.get():
                total += 20

        self.total_label.config(text=f"Total: {total} INR")

    def place_order(self):
        main_item = self.main_item_var.get()
        if not main_item:
            self.show_custom_messagebox("No Item Selected", "Please select a main item first!", "warning")
            return
        total = self.total_label.cget("text")
        message = f"Order placed!\n{main_item.capitalize()} - {total}\n\nThank you for your order!"
        self.show_custom_messagebox("Order Confirmed", message, "info")
        # Reset
        self.main_item_var.set("")
        self.update_step2()

    def show_custom_messagebox(self, title, message, msg_type="info"):
        # Create custom messagebox
        msg_window = Toplevel(self.root)
        msg_window.title(title)
        msg_window.geometry("400x200")
        msg_window.configure(bg="#009639")
        msg_window.resizable(False, False)
        msg_window.transient(self.root)
        msg_window.grab_set()

        # Center the window
        msg_window.geometry("+{}+{}".format(
            self.root.winfo_x() + (self.root.winfo_width() // 2) - 200,
            self.root.winfo_y() + (self.root.winfo_height() // 2) - 100
        ))

        # Title label
        title_label = Label(msg_window, text=title, font=("Fredoka One", 16, "bold"),
                           bg="#009639", fg="white")
        title_label.pack(pady=10)

        # Message label
        msg_label = Label(msg_window, text=message, font=("Fredoka One", 12),
                         bg="white", fg="#009639", wraplength=350, justify=CENTER)
        msg_label.pack(pady=10, padx=20, fill=BOTH, expand=True)

        # OK button
        ok_button = Button(msg_window, text="OK", font=("Arial", 12, "bold"),
                          bg="#FFD100", fg="#009639", command=msg_window.destroy)
        ok_button.pack(pady=10)

        # Wait for window to close
        msg_window.wait_window()

    def _on_mousewheel(self, event):
        self.canvas.yview_scroll(int(-1*(event.delta/120)), "units")

# Create the main window
root = Tk()
app = SubwayStyleOrderingApp(root)
root.mainloop()