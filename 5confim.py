import tkinter as tk
window = tk.Tk()
window.title("Grab N Bite")
window.geometry("600x600")
window.configure(bg="white") 

title = tk.Label(
    master=window,
    text="ORDER CONFIRMED !\nTHANK YOU FOR ORDERING",
    font=("BREMEN BD BT", 20,),
    bg="white"
)
title.pack(pady=40,)


button_frame = tk.Frame(window, bg="white")
button_frame.pack(pady=15)

continue_btn = tk.Button(
    button_frame,
    text="Main menu",
    font=("Arial", 12),
    bg="white",
    fg="black",
    width=10,
  
)
continue_btn.pack(side="left", padx=10)

exit_btn = tk.Button(
    button_frame,
    text="Exit",
    font=("Arial", 12),
    bg="white",
    fg="black",
    width=10,

)
exit_btn.pack(side="right", padx=10)


window.mainloop()
