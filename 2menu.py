import tkinter as tk
from tkinter import messagebox

menu_items = [
    {"name": "Cheese Pizza", "desc": "Mozzarella & tomato sauce.", "price": 5.00},
    {"name": "Veggie Burger", "desc": "Grilled veggies with sauce.", "price": 6.50},
    {"name": "Veggie Pasta", "desc": "Creamy Alfredo pasta.", "price": 7.00},
    {"name": "French Fries", "desc": "Crispy golden fries.", "price": 3.00},
    {"name": "Coke", "desc": "Chilled Coca-Cola.", "price": 2.50},
    {"name": "Water", "desc": "Mineral water", "price": 1.00}
]

def increase(i):
    val = int(qty_vars[i].get())
    qty_vars[i].set(val + 1)

def decrease(i):
    val = int(qty_vars[i].get())
    if val > 0:
        qty_vars[i].set(val - 1)

def continue_order():
    total = 0
    summary = ""
    for i, item in enumerate(menu_items):
        qty = int(qty_vars[i].get())
        if qty > 0:
            subtotal = qty * item["price"]
            total += subtotal
            summary += f"{item['name']} x{qty} = £{subtotal:.2f}\n"
    if not summary:
        messagebox.showwarning("Empty Order", "Please select at least one item.")
    else:
        summary += f"\nTotal: £{total:.2f}"
        messagebox.showinfo("Order Summary", summary)

def exit_app():
    window.destroy()

window = tk.Tk()
window.title("Grab N Bite")
window.geometry("600x600")
window.configure(bg="white") 

title = tk.Label(
    master=window,
    text="Main menu",
    font=("BREMEN BD BT", 25,),
    bg="white"
)
title.pack(pady=20,)

menu_frame = tk.Frame(window, bg="white")
menu_frame.pack(pady=5)

qty_vars = [tk.StringVar(value="0") for _ in menu_items]

for i, item in enumerate(menu_items):
    frame = tk.Frame(menu_frame, bg="white", bd=1, relief="ridge")
    frame.pack(fill="x", padx=25, pady=3)

    name_label = tk.Label(frame, text=item["name"], font=("Arial", 12, "bold"), bg="white", anchor="w")
    name_label.grid(row=0, column=0, sticky="w", padx=8, pady=(3, 0))

    desc_label = tk.Label(frame, text=item["desc"], font=("Arial", 9), bg="white", anchor="w")
    desc_label.grid(row=1, column=0, sticky="w", padx=8)

    price_label = tk.Label(frame, text=f"£{item['price']:.2f}", font=("Arial", 10, "bold"), bg="white")
    price_label.grid(row=0, column=1, padx=5)

    qty_frame = tk.Frame(frame, bg="")
    qty_frame.grid(row=1, column=1, padx=5, pady=(2, 4))

    dec_btn = tk.Button(qty_frame, text="-", command=lambda i=i: decrease(i), width=2)
    dec_btn.pack(side="left")

    qty_label = tk.Label(qty_frame, textvariable=qty_vars[i], width=3, bg="white")
    qty_label.pack(side="left", padx=2)

    inc_btn = tk.Button(qty_frame, text="+", command=lambda i=i: increase(i), width=2)
    inc_btn.pack(side="left")

button_frame = tk.Frame(window, bg="white")
button_frame.pack(pady=15)

exit_btn = tk.Button(
    button_frame,
    text="Exit",
    font=("Arial", 12),
    bg="white",
    fg="black",
    width=10,
    command=exit_app
)
exit_btn.pack(side="left", padx=10)

continue_btn = tk.Button(
    button_frame,
    text="Continue",
    font=("Arial", 12),
    bg="white",
    fg="black",
    width=10,
    command=continue_order
)
continue_btn.pack(side="right", padx=10)

window.mainloop()
