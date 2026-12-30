tasks = []

while True:
    print("\n1. Add task  2. View tasks  3. Exit")
    choice = input("Choose: ").strip()

    if choice == "1":
        task = input("Enter task: ").strip()
        if task:
            tasks.append(task)
            print("Added!")
    elif choice == "2":
        if not tasks:
            print("No tasks yet.")
        else:
            for i, t in enumerate(tasks, 1):
                print(f"{i}. {t}")
    elif choice == "3":
        break
    else:
        print("Invalid option.")
