import json
from gui import tree,messagebox,simpledialog
from email_send import sendemail
from new import refresh_tree

data_file = "students.json"

with open(data_file,"r") as file:
    data = json.load(file)

# def refresh_tree():
#     for item in tree.get_children():
#         tree.delete(item)

#     with open(data_file,"r") as file:
#         data = json.load(file)

#     for Email,details in data.items():
#         Name = details.get("name","")
#         exercises = details.get("Exercise",{})
        
#         pending =[]
#         completed = []

#         for ex,done in exercises.items():
#             if done:
#                 completed.append(ex)
#             else:
#                 pending.append(ex)

#         tree.insert("","end", iid=Email, text= Email, values=(Name,Email,",".join(pending),",".join(completed)))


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
        "Completed_exercise":{},
        "Progress%":{}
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

def email():
    with open(data_file,"r") as file:
        data = json.load(file)

    for email, details in data.items():
        emails = email
        names = details.get("name","")

        sendemail(emails,names)