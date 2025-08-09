tasks = []
while True:
    choice = input("Add/Remove/Show/Quit: ").lower()
    if choice == "add":
        task = input("Enter task: ")
        tasks.append(task)
    elif choice == "remove":
        task = input("Enter task to remove: ")
        if task in tasks:
            tasks.remove(task)
    elif choice == "show":
        print("Tasks:", tasks)
    elif choice == "quit":
        break