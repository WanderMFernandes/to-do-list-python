to_do_list = []

def show_menu():
    print("\n------ TASK MANAGER ------"
        "\n1 - Add task"
        "\n2 - To-do list" 
        "\n3 - Mark task as completed" 
        "\n4 - Exit")

def add_to_list():
    task = input("Type the task: ")
    to_do_list.append({"name": task, "done": False})
    print("Task added")

def list_tasks():
    if not to_do_list:
        print("No tasks registered.")
        return

    for index, task in enumerate(to_do_list):
        status = "✔" if task["done"] else " "
        print(f"{index + 1}. [{status}] {task['name']}")

def complete_task():
    list_tasks()
    if to_do_list:
        num = int(input("Enter the completed task number: ")) - 1
        if 0 <= num < len(to_do_list):
            to_do_list[num]["done"] = True
            print("Task marked as completed! ")
        else:
            print("Invalid number.")

while True:
    show_menu()
    option = input("    chose one: ")
    print("--------------------------")
    if option == "1":
        add_to_list()
    elif option == "2":
        list_tasks()
    elif option == "3":
        complete_task()
    elif option == "4" or option == "":
        print("Exiting...")
        break
    else:
        print("Invalid Option")
        continue
