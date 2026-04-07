tasks = []

while True:
    print("\n--- TO-DO LIST ---")
    print("1. View Tasks")
    print("2. Add Task")
    print("3. Exit")

    choice = input("Enter your choice: ")

    if choice == '1':
        if not tasks:
            print("No tasks yet!")
        else:
            for i, task in enumerate(tasks):
                print(f"{i+1}. {task}")

    elif choice == '2':
        task = input("Enter your task: ")
        tasks.append(task)
        print("Task added!")

    elif choice == '3':
        print("Goodbye!")
        break

    else:
        print("Invalid choice!")