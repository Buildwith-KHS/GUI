import tkinter as tk

window = tk.Tk()
window.title("Grab N Bite")
window.geometry("600x600")
window.configure(bg="white")

title = tk.Label(
    master=window,
    text="WELCOME To Grab N Bite",
    font=("BREMEN BD BT", 30, "bold"),
    bg="white"
)
title.pack(pady=30)

button_style = {
    "bg": "white",
    "fg": "black",
    "font": ("Arial", 12, "bold"),
    "width": 20,
    "height": 2,
    "relief": "flat",
    "bd": 1
}

Main_menu = tk.Button(window, text="Main menu", **button_style)
Main_menu.pack(pady=10)

Recommend_based_menu = tk.Button(window, text="Recommend based menu", **button_style)
Recommend_based_menu.pack(pady=10)

exit_app = tk.Button(window, text="Exit", command=window.destroy, **button_style)
exit_app.pack(pady=10)

window.mainloop()
