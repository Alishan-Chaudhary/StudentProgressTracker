import json
import tkinter as tk
from tkinter import ttk,messagebox

data_file = "students_details.json"

window = tk.Tk()
window.title("Editing data")
window.geometry("500x500")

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

    entries = []
    for i, heading in enumerate(headings):
        tk.Label(name_window, text=heading).pack()
        name = tk.Entry(name_window)
        name.insert(0, selected_values[i])  # Pre-fill with current data
        name.pack()
        entries.append(name)

    def save_changes():
        new_values = [entry.get() for entry in entries]  # Get all updated values

    # Update Treeview row with new values
        tree.item(selected, values=new_values)

    # Find index of the selected row in the Treeview
        item_index = tree.index(selected)

    # Update the original data dictionary with new values
        for i, heading in enumerate(headings):
            data[heading][item_index] = new_values[i]

    # Save the updated data back to JSON file
        with open(data_file, 'w') as f:
            json.dump(data, f, indent=4)
            
            messagebox.showinfo("Success", "Data updated successfully.")
            name_window.destroy()

    tk.Button(name_window,text="save",command=save_changes).pack()


edit = tk.Button(window,text="edit",command=edit_name)
edit.grid()
window.mainloop()
