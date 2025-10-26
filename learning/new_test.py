import tkinter as tk 
from tkinter import messagebox
import json

data_file = "students.json"

def load_data():
    with open(data_file,"r") as file:
        data = json.load(file)

def checkbox(data):
        email_window = tk.Toplevel()
        email_window.title("Email")
        email_window.geometry("300x300")
        text = tk.Label(email_window, text="Enter Student's Email")
        text.pack()
        

main_window = tk.Tk()
main_window.title("for check box")



main_window.mainloop()