my_tasks = []
 
def add_task():
    task = input("Enter your task: ")
    my_tasks.append(task)
    print(f"Task added: '{task}'\n")
 
def view_tasks():
    if len(my_tasks) == 0:
        print(" No tasks yet. Add some!\n")
    else:
        print("\nYour To-Do List:")
        print("-" * 30)
        for i, task in enumerate(my_tasks, 1):
            print(f"  {i}. {task}")
        print("-" * 30)
        print()
 
def main():
    print("=" * 30)
    print("  Welcome to DecodeLabs To-Do App")
    print("=" * 30)
 
    while True:
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Exit")
        choice = input("Choose an option (1/2/3): ")
 
        if choice == "1":
            add_task()
        elif choice == "2":
            view_tasks()
        elif choice == "3":
            print(" Goodbye!")
            break
        else:
            print("Invalid choice. Try again.\n")
 
if __name__ == "__main__":
    main()