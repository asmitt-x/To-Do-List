# Simple To-Do List Program

todo = []

while True:
    print("\n====== TO-DO LIST ======")
    print("1. Add Task")
    print("2. Show Tasks")
    print("3. Remove Task")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        task = input("Enter a new task: ")
        todo.append(task)
        print("Task added successfully!")

    elif choice == "2":
        if len(todo) == 0:
            print("No tasks available.")
        else:
            print("\nYour Tasks:")
            count = 1
            for task in todo:
                print(str(count) + ". " + task)
                count += 1

    elif choice == "3":
        if len(todo) == 0:
            print("No task to remove.")
        else:
            print("\nTasks:")
            count = 1
            for task in todo:
                print(str(count) + ". " + task)
                count += 1

            number = int(input("Enter task number to remove: "))

            if number >= 1 and number <= len(todo):
                removed = todo.pop(number - 1)
                print(removed, "removed successfully!")
            else:
                print("Invalid task number.")

    elif choice == "4":
        print("Thank you for using the To-Do List.")
        break

    else:
        print("Please enter a valid choice.")
        