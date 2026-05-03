import tkinter as tk

class FoodOrderingApp:
    def __init__(self, root):
        self.root = root
        self.root.title("McDonald's Food Ordering")
        self.root.geometry("800x700")
        self.root.configure(bg="#FFCC00")  # McDonald's yellow
        
        # Main frame
        self.main_frame = tk.Frame(root, bg="#FFCC00", padx=30, pady=30)
        self.main_frame.pack(expand=True, fill=tk.BOTH)
        
        # Title / Logo
        self.title_label = tk.Label(self.main_frame, text="🍔 McDonald's 🍟", font=("Impact", 32, "bold"), bg="#FFCC00", fg="#FF0000")
        self.title_label.grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
        # Simple Logo Canvas
        self.logo_canvas = tk.Canvas(self.main_frame, width=200, height=60, bg="#FFCC00", highlightthickness=0)
        self.logo_canvas.grid(row=1, column=0, columnspan=2, pady=(0, 20))
        # Draw golden arches (simplified)
        self.logo_canvas.create_arc(10, 10, 60, 50, start=0, extent=180, outline="#FFD700", width=5, style=tk.ARC)
        self.logo_canvas.create_arc(70, 10, 120, 50, start=0, extent=180, outline="#FFD700", width=5, style=tk.ARC)
        self.logo_canvas.create_arc(130, 10, 180, 50, start=0, extent=180, outline="#FFD700", width=5, style=tk.ARC)
        
        # Dish selection
        self.dish_label = tk.Label(self.main_frame, text="Select Your Meal:", font=("Arial Black", 14, "bold"), bg="#FFCC00", fg="#000000")
        self.dish_label.grid(row=2, column=0, sticky="w", pady=(0, 10))
        
        self.dish_var = tk.StringVar()
        self.dish_var.set("Big Mac")  # default
        self.dish_menu = tk.OptionMenu(self.main_frame, self.dish_var, "Big Mac", "McChicken", "Big Tasty", "Filet-O-Fish", command=self.update_addons)
        self.dish_menu.config(font=("Arial", 12, "bold"), bg="#FF0000", fg="#FFFFFF", relief=tk.RAISED, borderwidth=3, width=20)
        self.dish_menu.grid(row=2, column=1, pady=(0, 10), sticky="ew")
        
        # Quantity
        self.qty_label = tk.Label(self.main_frame, text="Quantity:", font=("Arial Black", 14, "bold"), bg="#FFCC00", fg="#000000")
        self.qty_label.grid(row=3, column=0, sticky="w", pady=(0, 10))
        
        self.qty_var = tk.IntVar(value=1)
        self.qty_spin = tk.Spinbox(self.main_frame, from_=1, to=10, textvariable=self.qty_var, font=("Arial", 12), width=5)
        self.qty_spin.grid(row=3, column=1, pady=(0, 10), sticky="w")
        
        # Add-ons selection
        self.addon_label = tk.Label(self.main_frame, text="Customize Your Order:", font=("Arial Black", 14, "bold"), bg="#FFCC00", fg="#000000")
        self.addon_label.grid(row=4, column=0, sticky="w", pady=(0, 10))
        
        self.addon_var = tk.StringVar()
        self.addon_var.set("extra cheese")  # default
        self.addon_menu = tk.OptionMenu(self.main_frame, self.addon_var, "extra cheese", "jalapeños")
        self.addon_menu.config(font=("Arial", 12, "bold"), bg="#FF0000", fg="#FFFFFF", relief=tk.RAISED, borderwidth=3, width=20)
        self.addon_menu.grid(row=4, column=1, pady=(0, 20), sticky="ew")
        
        # Calculate button
        self.calc_button = tk.Button(self.main_frame, text="Get Total", command=self.calculate_amount, font=("Arial Black", 16, "bold"), bg="#FF0000", fg="#FFFFFF", relief=tk.RAISED, borderwidth=3, padx=20, pady=10, width=15)
        self.calc_button.grid(row=5, column=0, columnspan=2, pady=(0, 10))
        
        # Place Order button
        self.order_button = tk.Button(self.main_frame, text="Place Order", command=self.place_order, font=("Arial Black", 14, "bold"), bg="#FFD700", fg="#000000", relief=tk.RAISED, borderwidth=3, padx=10, pady=5)
        self.order_button.grid(row=6, column=0, columnspan=2, pady=(0, 20))
        
        # Result label
        self.result_label = tk.Label(self.main_frame, text="", font=("Impact", 20, "bold"), bg="#FFCC00", fg="#FF0000", wraplength=500, justify="center")
        self.result_label.grid(row=7, column=0, columnspan=2)
        
        # Footer
        self.footer_label = tk.Label(self.main_frame, text="Enjoy your meal! 🍔🍟🥤", font=("Arial", 12, "italic"), bg="#FFCC00", fg="#000000")
        self.footer_label.grid(row=8, column=0, columnspan=2, pady=(20, 0))
        
        # Configure grid weights
        self.main_frame.grid_columnconfigure(1, weight=1)
    
    def update_addons(self, dish):
        # Update add-on options based on dish
        menu = self.addon_menu["menu"]
        menu.delete(0, "end")
        if dish in ["Big Mac", "Big Tasty"]:
            menu.add_command(label="extra cheese", command=lambda: self.addon_var.set("extra cheese"))
            menu.add_command(label="jalapeños", command=lambda: self.addon_var.set("jalapeños"))
            self.addon_var.set("extra cheese")
        elif dish == "McChicken":
            menu.add_command(label="extra mayo", command=lambda: self.addon_var.set("extra mayo"))
            menu.add_command(label="lettuce wrap", command=lambda: self.addon_var.set("lettuce wrap"))
            self.addon_var.set("extra mayo")
        elif dish == "Filet-O-Fish":
            menu.add_command(label="extra tartar", command=lambda: self.addon_var.set("extra tartar"))
            menu.add_command(label="cheese", command=lambda: self.addon_var.set("cheese"))
            self.addon_var.set("extra tartar")
    
    def calculate_amount(self):
        dish = self.dish_var.get()
        addon = self.addon_var.get()
        qty = self.qty_var.get()
        
        base_prices = {
            "Big Mac": 5.99,
            "McChicken": 4.99,
            "Big Tasty": 6.99,
            "Filet-O-Fish": 5.49
        }
        
        addon_costs = {
            "extra cheese": 0.50,
            "jalapeños": 0.30,
            "extra mayo": 0.20,
            "lettuce wrap": 0.00,
            "extra tartar": 0.40,
            "cheese": 0.50
        }
        
        if dish in base_prices:
            total = (base_prices[dish] + addon_costs.get(addon, 0)) * qty
            amount = f"${total:.2f}"
        else:
            amount = "Invalid selection"
        
        self.result_label.config(text=f"Your total for {qty} x {dish} with {addon} is {amount}")
        self.animate_result()
    
    def place_order(self):
        dish = self.dish_var.get()
        qty = self.qty_var.get()
        addon = self.addon_var.get()
        
        # Create custom styled dialog
        dialog = tk.Toplevel(self.root)
        dialog.title("Order Confirmation")
        dialog.geometry("450x300")
        dialog.configure(bg="#FFCC00")
        dialog.resizable(False, False)
        
        # Center the dialog
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Dialog content
        title_label = tk.Label(dialog, text="🍔 Order Placed! 🍟", font=("Impact", 24, "bold"), bg="#FFCC00", fg="#FF0000")
        title_label.pack(pady=(20, 10))
        
        msg_label = tk.Label(dialog, text=f"Thank you! Your order of\n{qty} x {dish} with {addon}\nhas been placed.", font=("Arial", 14, "bold"), bg="#FFCC00", fg="#000000", justify="center")
        msg_label.pack(pady=(0, 10))
        
        enjoy_label = tk.Label(dialog, text="Enjoy your McDonald's meal!", font=("Arial", 16, "bold"), bg="#FFCC00", fg="#088FB8")
        enjoy_label.pack(pady=(0, 20))
        
        # Add some animation to the dialog
        self.animate_dialog(dialog)
        
        ok_button = tk.Button(dialog, text="OK", command=dialog.destroy, font=("Arial Black", 14, "bold"), bg="#FF0000", fg="#FFFFFF", relief=tk.RAISED, borderwidth=3, padx=20, pady=8)
        ok_button.pack()
    
    def animate_dialog(self, dialog):
        # Simple fade-in effect by changing background color briefly
        dialog.configure(bg="#FFFFFF")
        self.root.after(100, lambda: dialog.configure(bg="#FFCC00"))
    
    def animate_result(self):
        # Simple animation: change color briefly
        original_fg = "#FF0000"
        self.result_label.config(fg="#FFFFFF")
        self.root.after(200, lambda: self.result_label.config(fg="#73FF00"))
        self.root.after(400, lambda: self.result_label.config(fg=original_fg))

if __name__ == "__main__":
    root = tk.Tk()
    app = FoodOrderingApp(root)
    root.mainloop()
