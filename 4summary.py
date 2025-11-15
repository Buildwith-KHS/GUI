import tkinter as tk

order_summary= {
    "Cheese Pizza": {"qnt": 1, "price": 5.00},
    "Veggie Burger": {"qnt": 1, "price": 5.50},
    "Veggie Pasta": {"qnt": 1, "price": 7.00},
    "French Fries": {"qnt": 1, "price": 3.00},
    "Coke": {"qnt": 1, "price": 2.50}
}
window = tk.Tk()
window.title("Grab N Bite")
window.geometry("600x600")
window.configure(bg="white") 

title = tk.Label(
    master=window,
    text="Summary",
    font=("BREMEN BD BT", 25,),
    bg="white"
)
title.pack(pady=20)
frame = tk.Frame(master=window, bg="white")
frame.pack(pady=5)

total_cost = 0
index = 1

for item, details in order_summary.items():
    qty = details["qnt"]
    price = details["price"]

    if qty > 0:
        line_cost = qty * price
        total_cost += line_cost

        tk.Label(frame, text=f"{index}. {item}", font=("Arial", 12), bg="white").grid(row=index, column=4, sticky="w", padx=20)
        tk.Label(frame, text=f"x{qty}", font=("Arial", 12), bg="white").grid(row=index, column=5, padx=15)
        tk.Label(frame, text=f"= £{line_cost:.2f}", font=("Arial", 12), bg="white").grid(row=index, column=6)

        index += 1

total=tk.Label(window, text=f"Total = £{total_cost:.2f}", font=("Arial", 14, "bold"), bg="white").pack(pady=10)
email_box=tk.Label(window, text="Order confirmation mail? Yes  No", font=("Arial", 11), bg="white").pack(pady=5)

email_entry = tk.Entry(window, width=35, bd=2)
email_entry.pack()

   
button_frame = tk.Frame(window, bg="white")
button_frame.pack(pady=15)

exit_btn = tk.Button(
    button_frame,
    text="Exit",
    font=("Arial", 12),
    bg="white",
    fg="black",
    width=10,
   
)
exit_btn.pack(side="left", padx=10)

continue_btn = tk.Button(
    button_frame,
    text="confirm",
    font=("Arial", 12),
    bg="white",
    fg="black",
    width=10,
)
continue_btn.pack(side="right", padx=10)

window.mainloop()



