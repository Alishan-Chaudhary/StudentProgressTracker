import tkinter as tk
from tkinter import ttk,messagebox,simpledialog
import json

data_file = "students.json"

with open(data_file,"r") as file:
    data = json.load(file)

root = tk.Tk()
root.title("students progress tracker ")

tree = ttk.Treeview(root, columns=("Name", "Eail","Pending Exercises","Completed Exercises","Progress%" ), show="headings")
tree.heading("Name", text="Name")
tree.heading("Eail", text="Email")
tree.heading("Pending Exercises" ,text="Pending Exercises")
tree.heading("Completed Exercises", text="Completed Exercises")
tree.heading("Progress%",text="Progress%")

# tree.column("Pending Exercises",width=400)
# tree.column("Completed Exercises",width=400)


for email,details in data.items():
    Name = details.get("name")
    exercise = details.get("Exercise")

    completed = []
    pending =[]
    for ex, done in exercise.items():
        if done:
            completed.append(ex)
        else:
            pending.append(ex)

    tree.insert("","end", values=(Name,email,",".join(pending),",".join(completed)))

tree.pack()

def refresh_tree():
    # Clear existing tree items
    for item in tree.get_children():
        tree.delete(item)

    # Reload data from JSON
    with open(data_file, "r") as file:
        data = json.load(file)

    # Insert updated rows
    for email, info in data.items():
        exercises = info["Exercise"]
        completed = sum(exercises.values())
        total = len(exercises)
        progress = round((completed / total) * 100, 2)
        pending = total - completed
        tree.insert("", "end", values=(info["name"], email, pending, completed, f"{progress}%"))



def enroll_student():
    name = simpledialog.askstring("Enroll Student", "Enter Student Name:")
    if not name:
        return
    email = simpledialog.askstring("Enroll Student", "Enter Student Email:")
    if not email:
        return

    if email in data:
        messagebox.showerror("Error", "This email is already enrolled.")
        return

    # --- Default Exercise Structure ---
    exercise_template = {
        "Basics": False, "String": False, "Input Output": False, "Fromatting": False,
        "Conditional": False, "List": False, "Data Structure": False, "Set": False,
        "Dictionary": False, "Loop": False, "Function": False, "File Handling": False,
        "Exception": False, "OOP": False, "Library": False, "Database": False,
        "Proj_1": False, "Proj_2": False
    }

    data[email] = {
        "name": name,
        "Exercise": exercise_template,
        "Completed_exercise": {},
        "Progress%": {}
    }

    # --- Save to JSON ---
    with open(data_file, "w") as file:
        json.dump(data, file, indent=4)

    refresh_tree()
    messagebox.showinfo("Success", f"{name} has been enrolled successfully!")

enroll_btn = ttk.Button(root, text="Enroll New Student", command=enroll_student)
enroll_btn.pack(pady=5)

# def enroll():
#     name_window = tk.Toplevel()
#     name_window.title("Name")
#     text = tk.Label(name_window,text="Enter the student name")
#     text.pack()
#     name =  tk.Entry()
#     name.pack()

root.mainloop()



