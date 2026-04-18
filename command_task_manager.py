import json

try:
    with open(r"tasks.json", "r", encoding = "utf-8") as tasks:
        task_list = json.load(tasks)
except json.decoder.JSONDecodeError:
    task_list = list()
except FileNotFoundError:
    task_list = list()

def save_tasks():
    with open(r"tasks.json", "w", encoding = "utf-8") as list_json:
        json.dump(task_list, list_json)

while True:
    # menu list
    print(
        "Menu\n"
        "1. Add Task\n" 
        "2. View Tasks\n" 
        "3. Check or Uncheck Task\n" 
        "4. Delete Task\n"
        "5. Exit"
        )
    menu_input = input("Please type a number corresponding to a task: ")

    # add a task
    if menu_input == "1":
        print("\nAdd task selected")
        new_task = input("Enter your task: ")
        task_list.append({"task": new_task, "complete": False})
        save_tasks()
        print("Task added successfully\n")

    # view task list
    elif menu_input == "2":
        print("\nView tasks selected")
        if not task_list:
            print("Task list empty. Add some tasks!\n")
            continue
        for (index, task_dic) in enumerate(task_list):
            if task_dic["complete"]:
                check = "[x]"
            else:
                check = "[ ]"
            print(f"{index + 1}. {task_dic['task']} {check}")
        print()

    # check or uncheck tasks
    elif menu_input == "3":
        print("\nCheck or uncheck task selected")
        mark_task = input("Enter task number: ")
        try:
            mark_task = int(mark_task) - 1
            if 0 <= mark_task < len(task_list):
                task_list[mark_task]["complete"] = not task_list[mark_task]["complete"]
                save_tasks()
                print("Task changed successfully")
            else:
                print("Invalid task number")
        except ValueError:
            print("Invalid task number\n")
            continue
        print()

    # delete tasks
    elif menu_input == "4":
        print("\nDelete task selected")
        remove_task = input("Enter task number: ")
        try:
            remove_task = int(remove_task) - 1
            if 0 <= remove_task < len(task_list):
                task_list.remove(task_list[remove_task])
                save_tasks()
                print("Task deleted successfully")
            else:
                print("Invalid task number")
        except ValueError:
            print("Invalid task number\n")
            continue   
        print()

    # exit program
    elif menu_input == "5":
        print("\nExit selected")
        print("Goodbye\n")
        break
    else:
        print("Invalid menu number")