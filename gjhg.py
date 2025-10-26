import json
import tkinter as tk
from tkinter import ttk,messagebox

data_file = "students_details.json"

window = tk.Tk()
window.title("Editing data")
window.geometry("500x500")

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

with open(data_file,'r') as file:
    data = json.load(file)


headings = list(data.keys())

max_len = max(len(values) for values in data.values())


for key in data:
    while len(data[key])<max_len:
        data[key].append("")


tree = ttk.Treeview(window,columns=headings,show="headings")
for heading in headings:
    tree.heading(heading,text=heading)
    tree.column(heading,width=150,anchor="center")
    



for row in zip(*[data[key] for key in headings]):
    tree.insert("","end",values=row)

tree.grid()



def edit_name():
    selected = tree.focus()
    if not selected:
        messagebox.showwarning("No selection", "Please select a row to edit.")
        return
    selected_values = tree.item(selected, 'values')

    name_window = tk.Toplevel()
    name_window.title("name")
    name_window.geometry("300x300")
    text = tk.Label(name_window,text="Enter Student Name")
    text.pack()


    name_index = headings.index("Name")
    
    tk.Label(name_window, text="Name").pack()
    name_entry = tk.Entry(name_window)
    name_entry.insert(0, selected_values[name_index])  # Pre-fill with current name
    name_entry.pack()


    def save_changes():
        new_values = name_entry.get() 

        tree.item(selected, values=new_values)

        item_index = tree.index(selected)

        data["Name"][item_index]= new_values

        with open(data_file, 'w') as f:
            json.dump(data, f)
            
            messagebox.showinfo("Success", "Data updated successfully.")
            name_window.destroy()
        refresh_tree()

    tk.Button(name_window,text="save",command=save_changes).pack()


edit = tk.Button(window,text="edit",command=edit_name)
edit.grid()
window.mainloop()
