import tkinter as tk
from tkinter import ttk,messagebox,simpledialog
import json


data_file = "students.json"

with open(data_file,"r") as file:
    data = json.load(file)


main_window = tk.Tk()
main_window.title("Students progress tracker")

def tree():
    tree = ttk.Treeview(main_window,columns=("Name","Email","Pending","Completed","Progress"),show="headings")
    tree.heading("Name",text="Name")
    tree.heading("Email",text="Email")
    tree.heading("Pending",text="Pending Exercise")
    tree.heading("Completed",text="Completed Exercises")
    tree.heading("Progress",text="Progress%")
    tree.pack()







main_window.mainloop()