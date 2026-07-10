import json
try:
    with open("tasks.json","r") as file:
        todolist= json.load(file)
except FileNotFoundError:
    todolist=[]

print("WELCOME TO THE TO DO LIST GENERATOR!!😊")
answer="yes"
while answer=="yes":
    To_do= input("What do you want to do(Give the number)?- 1. Add, 2. View, 3. Delete, 4. Mark Complete: ")
    if To_do=="1":
        task_name=input("Enter task name: ")
        todolist.append({"task" : task_name.strip().lower(), "status": "Not Done"})
    elif To_do=="2":
        if not todolist:
            print("No tasks added. ")
        else: 
            for index, task in enumerate(todolist):
                print(f"{index+1}. {task}")
    elif To_do=="3":
        task=input("Enter the task name:")
        for tasks in todolist:
            if task.strip().lower() in tasks["task"]:
                todolist.remove(tasks)
                break
    elif To_do=="4":
        task=input("Enter the task name: ")
        for tasks in todolist:
            if task.strip().lower() in tasks["task"]:
                tasks["status"]="Done" 
                break
    else:
        print("Invalid number. Enter numbers from 1 to 4")

    answer=input("Do you want to continue?: (yes/no): ")

with open("tasks.json","w") as file:
    json.dump(todolist,file)



