import tkinter as tk
from tkinter import ttk,messagebox,simpledialog
import json
# from functions import refresh_tree
# from functions import enroll_students

data_file = "students.json"

with open(data_file,"r") as file:
    data = json.load(file)


main_window = tk.Tk()
main_window.title("Students progress tracker")

window_width = 600
window_height = 400

screen_width = main_window.winfo_screenwidth()
screen_height = main_window.winfo_screenheight()

center_x = int((screen_width - window_width) / 2)
center_y = int((screen_height - window_height) / 2)

main_window.geometry(f"{window_width}x{window_height}+{center_x}+{center_y}")

tree = ttk.Treeview(main_window,columns=("Name","Email","Pending","Completed","Progress"),show="headings")
tree.heading("Name",text="Name")
tree.heading("Email",text="Email")
tree.heading("Pending",text="Pending Exercise")
tree.heading("Completed",text="Completed Exercises")
tree.heading("Progress",text="Progress%")


def refresh_tree():
    for item in tree.get_children():
        tree.delete(item)

    with open(data_file,"r") as file:
        data = json.load(file)

    for Email,details in data.items():
        Name = details.get("name","")
        exercises = details.get("Exercise",{})
        
        pending =[]
        completed = []

        for ex,done in exercises.items():
            if done:
                completed.append(ex)
            else:
                pending.append(ex)

        progress =round((len(completed)/len(exercises))*100,2)
        progress = f"{progress}%"

        tree.insert("","end", iid=Email, text= Email, values=(Name,Email,",".join(pending),",".join(completed),progress))



def enroll_students():
    name = simpledialog.askstring("Enroll Student Name", "Enter student Name")
    if not name:
        return
    email = simpledialog.askstring("Enroll Student Email","Enter Email")
    if not email:
        return
    
    if email in data:
        messagebox.showerror("Email Duplication probability","This eamil is already enrolled.")
        return
    
    exercises_template = {
        "Basics": False,
        "String": False,
        "Input Output": False,
        "Fromatting": False,
        "Conditional": False,
        "List": False,
        "Data Structure": False,
        "Set": False,
        "Dictionary": False,
        "Loop": False,
        "Function": False,
        "File Handling": False,
        "Exception": False,
        "OOP": False,
        "Library": False,
        "Database": False,
        "Proj_1": False,
        "Proj_2": False
        }
    
    data[email]={
        "name":name,
        "Exercise":exercises_template,
        "Completed_exercise":[],
        "Progress%":()
    }

    with open(data_file,"w") as file:
        json.dump(data,file,indent=4)

    refresh_tree()    

def edit_name():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("No selection", "Please select a record to edit.")
        return

    # Get the JSON key (assuming stored in text or iid)
    old_email =selected_item[0]

    # Ask for new name
    new_name = simpledialog.askstring("Edit Name", "Enter new name:")
    new_email = simpledialog.askstring("Edit Email","Enter the new email")
   
    with open(data_file,"r") as file:
        data = json.load(file)
      
    if old_email not in data:
        messagebox.showerror("Error","Selected item not found")
        return
    
    if not new_name:
        new_name= data[old_email]["name"]
    if not new_email:
        new_email = old_email

    if new_email != old_email:
        if new_email in data:
            messagebox.showerror("ERROR","Email already exist!")
            return
        data[new_email]= data.pop(old_email)

    data[new_email]["name"] = new_name

    with open(data_file, "w") as file:
        json.dump(data, file, indent=4)

    messagebox.showinfo("Success", f"Name updated to '{new_name}'.")
    refresh_tree()

def remove():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showerror("ERROR","Please select a record to remove!")
     
    item_index= selected_item[0]

    with open(data_file,"r") as file:
        data =json.load(file)

    if item_index not in data:
        messagebox.showerror("error", "item not found")

    data.pop(item_index)
    # del data[item_index]

    with open (data_file,"w") as file:
        json.dump(data,file,indent=4)
    
    refresh_tree()

from email_send import sendemail

def email():
    with open(data_file,"r") as file:
        data = json.load(file)

    for email, details in data.items():
        emails = email
        names = details.get("name","")

        sendemail(emails,names)

def checkbox():
    selected_item = tree.selection()
    if not selected_item:
        messagebox.showwarning("Selection ERROR","Please select a record!")
        return
    
    def save_data(data):
        with open(data_file, "w") as f:
            json.dump(data, f, indent=4)

    check_window = tk.Toplevel()
    check_window.title("Check")
    check_window.geometry("300x300")

    email =selected_item[0]
    

    # with open(data_file,"r") as file:
    #     data = json.load(file)
    

    exercises = data[email]["Exercise"]

    checked = {}
    exercises_list = list(exercises.items())

    # for emails, details in data.items():
    #     items = details.get("Exercise","")

    frame = tk.Frame(check_window)
    frame.grid(padx=20, pady=10) 

    num_columns = 3   # 👈 change this for more/fewer columns
    num_rows = (len(exercises_list) + num_columns - 1) // num_columns

    for i, (ex ,value) in enumerate(exercises.items()):
        row = i % num_rows
        col = i // num_rows
        var = tk.BooleanVar(value=value)
        chk = tk.Checkbutton(frame,text=ex,variable=var)
        chk.grid(row=row,column=col)
        checked[ex] = var
        

    def ok():
        for ex in exercises:
            exercises[ex] = checked[ex].get()   
        
        save_data(data) 

        messagebox.showinfo("Saved","SAved")

        check_window.destroy()
        refresh_tree()
    tk.Button(check_window,text="Ok",command=ok).grid()


    
        
 
button_frame = tk.Frame()
button_frame.grid(row=0, column=0, sticky="nsew", padx=10, pady=10)

enroll_button = ttk.Button(button_frame,text="Enroll",command=enroll_students)
enroll_button.grid(row=0, column=0, padx=10, pady=10)

edit_button = ttk.Button(button_frame,text="Edit",command=edit_name)
edit_button.grid(row=0, column=1)

check = ttk.Button(button_frame,text="check",command=checkbox)
check.grid(row=0, column=2,padx=10,pady=10)

remove_button = ttk.Button(button_frame, text="remove",command=remove)
remove_button.grid(row=0, column=3,padx=10,pady=10)

email = ttk.Button(button_frame,text="send email", command=email)
email.grid(row=0,column=4,padx=10, pady=10)


for item in tree.get_children():
    tree.delete(item)

with open(data_file,"r") as file:
    data = json.load(file)

for Email,details in data.items():
    Name = details.get("name","")
    exercises = details.get("Exercise",{})
        
    pending =[]
    completed = []

    for ex,done in exercises.items():
        if done:
            completed.append(ex)
        else:
            pending.append(ex)

    progress =round((len(completed)/len(exercises))*100,2)
    progress = f"{progress}%"

    tree.insert("","end", iid=Email, text= Email, values=(Name,Email,",".join(pending),",".join(completed),progress))

tree.grid(row=1, column=0, padx=20, pady=20, sticky="nsew")

main_window.grid_rowconfigure(1, weight=1)
main_window.grid_columnconfigure(0, weight=1)


main_window.mainloop()