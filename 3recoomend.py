import tkinter as tk
window = tk.Tk()
window.title("Grab N Bite")
window.geometry("600x600")
window.configure(bg="white") 

title = tk.Label(
    master=window,
    text="Recommend based menu",
    font=("BREMEN BD BT", 25,),
    bg="white"
)
title.pack(pady=30,)

button_style = {
    "bg": "black",
    "fg": "black",
    "font": ("Arial", 12,),
    "width": 20,
    "height": 2,
    "relief": "flat",}

Age = ()
Food_type=()
exit_app=()

Age = tk.Button(window, text="Age", command=Age, **button_style)
Age.pack(pady=10)

Food_type = tk.Button(window, text=" Food type", command=Food_type, **button_style)
Food_type.pack(pady=10)

exit_app = tk.Button(window, text="Exit", command=exit_app, **button_style)
exit_app.pack(pady=10)
window.mainloop()

