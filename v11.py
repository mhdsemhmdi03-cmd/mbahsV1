#update
#ToDoList
tasks = []

def add_task():
    task = input("Enter task: ")
    tasks.append(task)
    print("Task added successfully")

def show_tasks():
    if len(tasks) == 0:
        print("No tasks")
    else:
        for i in range(len(tasks)):
            print(i+1, "-", tasks[i])

def remove_task():
    show_tasks()
    num = int(input("Which task remove? "))
    tasks.pop(num-1)
    print("Removed")

while True:
    print("\n1.Add Task")
    print("2.Show Tasks")
    print("3.Remove Task")
    print("4.Exit")

    choice = input("Choose: ")

    if choice == "1":
        add_task()
    elif choice == "2":
        show_tasks()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        break
    else:
        print("Wrong choice")