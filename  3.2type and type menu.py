'''import tkinter as tk
window = tk.Tk()
window.title("Grab N Bite")
window.geometry("500x600")
window.configure(bg="white") 

title = tk.Label(
    master=window,
    text="Food type",
    font=("BREMEN BD BT", 25,),
    bg="white"
)
title.pack(pady=20,)

button_style = {
    "bg": "black",
    "fg": "blue",
    "font": ("Arial", 12,),
    "width": 20,
    "height": 2,
    "relief": "flat",}

vegan = ()
vegeterian=()
exit_app=()

vegan= tk.Button(window, text="Vegan", command=vegan, **button_style)
vegan.pack(pady=10)

vegeterian= tk.Button(window, text="Vegeterian", command=vegeterian, **button_style)
vegeterian.pack(pady=10)

exit_app = tk.Button(window, text="Exit", command=exit_app, **button_style)
exit_app.pack(pady=10)
window.mainloop()'''



import tkinter as tk

def increase(qty_var):
    qty_var.set(str(int(qty_var.get()) + 1))

def decrease(qty_var):
    val = int(qty_var.get())
    if val > 0:
        qty_var.set(str(val - 1))

vegan = [
    {"name": "Veggie Burger", "desc": "Grilled veggies with sauce.", "price": 6.50},
    {"name": "Veggie Pasta", "desc": "Creamy Alfredo pasta.", "price": 7.00},
    {"name": "Coke", "desc": "Chilled Coca-Cola.", "price": 2.50},
    {"name": "Water", "desc": "Mineral water", "price": 1.00}
]

vegetarian = [
    {"name": "Cheese Pizza", "desc": "Mozzarella & tomato sauce.", "price": 5.00},
    {"name": "French Fries", "desc": "Crispy golden fries.", "price": 3.00},
    {"name": "Coke", "desc": "Chilled Coca-Cola.", "price": 2.50},
    {"name": "Water", "desc": "Mineral water", "price": 1.00}
]

window = tk.Tk()
window.title("Grab N Bite")
window.geometry("600x600")
window.configure(bg="white") 

columns_frame = tk.Frame(window, bg="white")
columns_frame.pack(pady=10, fill="both", expand=True)

vegan_frame = tk.Frame(columns_frame, bg="white")
vegan_frame.pack(side="left", padx=5, fill="both", expand=True)

vegetarian_frame = tk.Frame(columns_frame, bg="white")
vegetarian_frame.pack(side="right", padx=5, fill="both", expand=True)

def create_menu(parent, title_text, items):
    tk.Label(parent, text=title_text, font=("BREMEN BD BT", 20), bg="white").pack(pady=5)
    qty_vars = [tk.StringVar(value="0") for _ in items]

    for i, item in enumerate(items):
        frame = tk.Frame(parent, bg="white", bd=1, relief="ridge")
        frame.pack(fill="x", padx=5, pady=3)

        tk.Label(frame, text=item["name"], font=("Arial", 11, "bold"), bg="white", anchor="w").grid(row=0, column=0, sticky="w", padx=5)
        tk.Label(frame, text=item["desc"], font=("Arial", 9), bg="white", anchor="w").grid(row=1, column=0, sticky="w", padx=5)
        tk.Label(frame, text=f"£{item['price']:.2f}", font=("Arial", 10, "bold"), bg="white").grid(row=0, column=1, padx=5)

        qty_frame = tk.Frame(frame, bg="white")
        qty_frame.grid(row=1, column=1, padx=5, pady=2)
        tk.Button(qty_frame, text="-", command=lambda i=i: decrease(qty_vars[i]), width=2).pack(side="left")
        tk.Label(qty_frame, textvariable=qty_vars[i], width=3, bg="white").pack(side="left", padx=2)
        tk.Button(qty_frame, text="+", command=lambda i=i: increase(qty_vars[i]), width=2).pack(side="left")

    return qty_vars

vegan_qty_vars = create_menu(vegan_frame, "Vegan", vegan)
vegetarian_qty_vars = create_menu(vegetarian_frame, "Vegetarian", vegetarian)

button_frame = tk.Frame(window, bg="white")
button_frame.pack(pady=5)
tk.Button(button_frame, text="Exit", font=("Arial", 12), bg="white", fg="black", width=10, command=window.destroy).pack(side="left", padx=10)
tk.Button(button_frame, text="Continue", font=("Arial", 12), bg="white", fg="black", width=10).pack(side="right", padx=10)

window.mainloop()



