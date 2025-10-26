import tkinter as tk
from tkinter import ttk, messagebox
import json

data_file = "students_details.json"

window = tk.Tk()
window.title("Students Record")

def refresh_tree():
    for item in tree.get_children():
        tree.delete(item)

    with open(data_file, 'r') as file:
        data = json.load(file)

    max_len = max(len(values) for values in data.values())
    for key in data:
        while len(data[key]) < max_len:
            data[key].append("")

    for row in zip(*[data[key] for key in data.keys()]):
        tree.insert("", "end", values=row)

def enroll():
    name_window = tk.Toplevel()
    name_window.title("name")
    name_window.geometry("300x300")
    text = tk.Label(name_window, text="Enter Student Name")
    text.pack()
    name = tk.Entry(name_window)
    name.pack()

    def add_name():
        with open(data_file, 'r') as file:
            data = json.load(file)

        data['Name'].append(name.get())

        with open(data_file, 'w') as file:
            json.dump(data, file, indent=4)  

        email_window = tk.Toplevel()
        email_window.title("Email")
        email_window.geometry("300x300")
        email = tk.Entry(email_window)
        email.pack()
        name_window.destroy()

        def add_email():
            with open(data_file, "r") as file:
                data = json.load(file)

            data["Email Address"].append(email.get())

            with open(data_file, 'w') as file:
                json.dump(data, file, indent=4)  
            email_window.destroy()
            refresh_tree()

        ok_button = tk.Button(email_window, text="Ok", command=add_email)
        ok_button.pack()

    ok_button = tk.Button(name_window, text="Ok", command=add_name)
    ok_button.pack()

enroll_button = tk.Button(window, text="Enroll Student", command=enroll)
enroll_button.grid(row=0, column=0, padx=10, pady=10)

def edit():
    select = tree.focus()
    if not select:
        messagebox.showwarning("No selection", "Please select an item to edit!!!")
        return
    value = tree.item(select, 'values')

    name_edit = tk.Toplevel()
    name_edit.title("Edit Name")
    name_edit.geometry("300x300")
    text = tk.Label(name_edit, text="Edit Student Name")
    text.pack()

    name_index = headings.index("Name")
    name = tk.Entry(name_edit)
    name.insert(0, value[name_index])
    name.pack()

    def edit_name():
        new_name = name.get()

        item_index = tree.index(select)

        with open(data_file, 'r') as file:
            data = json.load(file)

        data["Name"][item_index] = new_name

        with open(data_file, 'w') as file:
            json.dump(data, file, indent=4) 

        name_edit.destroy()
        refresh_tree()

        email_window = tk.Toplevel()
        email_window.title("Email")
        email_window.geometry("300x300")
        text = tk.Label(email_window, text="Enter Student's Email")
        text.pack()
        email_index = headings.index("Email Address")
        email = tk.Entry(email_window)
        email.insert(0, value[email_index])
        email.pack()

        def edit_email():
            new_email = email.get()

            with open(data_file, 'r') as file:
                data = json.load(file)

            data["Email Address"][item_index] = new_email

            with open(data_file, 'w') as file:
                json.dump(data, file, indent=4)  

            email_window.destroy()
            refresh_tree()

        ok_button = tk.Button(email_window, text="ok", command=edit_email)
        ok_button.pack()

    ok_button = tk.Button(name_edit, text="ok", command=edit_name)
    ok_button.pack()

edit_button = tk.Button(window, text="Edit Student", command=edit)
edit_button.grid(row=0, column=1, padx=10, pady=10)

def remove():
    selected_item = tree.selection()
    if selected_item:
        item = tree.item(selected_item)
        name = item['values'][0]
        email = item['values'][1]

        with open(data_file, 'r') as file:
            data = json.load(file)

        index_to_remove = None
        for i, (n, e) in enumerate(zip(data["Name"], data["Email Address"])):
            if n == name and e == email:
                index_to_remove = i
                break

        if index_to_remove is not None:
            data["Name"].pop(index_to_remove)
            data["Email Address"].pop(index_to_remove)

            with open(data_file, "w") as file:
                json.dump(data, file, indent=4)  

    refresh_tree()

remove_button = tk.Button(window, text="Remove Student", command=remove)
remove_button.grid(row=0, column=2, padx=10, pady=10)

def check():
    selected_item = tree.selection()
    item = tree.item(selected_item)
    complete = item['values'][4]

    with open(data_file, 'r') as file:
        data = json.load(file)

    def submit():
        for ex, var in checkbox_vars.items():
            if var.get():
                if ex in data["Pending Exercise"][0]:
                    data["Pending Exercise"][0].remove(ex)
                if "Completed Exercise" not in data:
                    data["Completed Exercise"] = []
                if ex not in data["Completed Exercise"]:
                    data["Completed Exercise"].append(ex)
        with open(data_file, 'w') as file:
            json.dump(data, file, indent=4)
        check_window.destroy()

    check_window = tk.Toplevel()
    check_window.title("Completed Exercises")
    text = tk.Label(check_window, text="Mark the completed Exercises.")
    text.pack()

    checkbox_vars = {}

    tk.Label(check_window, text="Pending Exercises", font=("Arial", 14, "bold")).pack()

    for exercise in data["Pending Exercise"][0]:  # Flattened list access
        var = tk.BooleanVar()
        chk = tk.Checkbutton(check_window, text=exercise, variable=var)
        chk.pack(anchor='w')
        checkbox_vars[exercise] = var

    submit_btn = tk.Button(check_window, text="Mark as Completed", command=submit)
    submit_btn.pack(pady=10)

check_button = tk.Button(window,text="check",command=check)
check_button.grid(row=0, column=3, padx=10, pady=10)


with open(data_file, 'r') as file:
    data = json.load(file)

headings = list(data.keys())

max_len = max(len(values) for values in data.values())

for key in data:
    while len(data[key]) < max_len:
        data[key].append("")

tree = ttk.Treeview(window, columns=headings, show="headings")
for heading in headings:
    tree.heading(heading, text=heading)
    tree.column(heading, width=150, anchor="center")

for row in zip(*[data[key] for key in headings]):
    tree.insert("", "end", values=row)

tree.grid()

window.mainloop()
