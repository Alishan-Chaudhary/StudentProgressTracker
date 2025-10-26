import json
from new import tree,data_file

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

        tree.insert("","end", iid=Email, text= Email, values=(Name,Email,",".join(pending),",".join(completed)))

