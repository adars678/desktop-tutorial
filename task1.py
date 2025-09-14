def load_tasks():
    tasks = []
    try:
        with open("tasks.txt", "r") as f:
            for line in f:
                parts = line.strip().split("|")
                if len(parts) == 2:
                    task, status = parts
                    tasks.append({"title": task, "done": status == "True"})
    except FileNotFoundError:
        pass
    return tasks

def save_tasks(tasks):
    with open("tasks.txt", "w") as f:
        for task in tasks:
            f.write(f"{task['title']}|{task['done']}\n")

def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks yet!\n")
    else:
        print("\nYour To-Do List:")
        for i, task in enumerate(tasks, 1):
            status = "✔️" if task["done"] else "❌"
            print(f"{i}. {task['title']} [{status}]")

def main():
    tasks = load_tasks()
    while True:
        print("\n--- To-Do List ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose: ")

        if choice == "1":
            title = input("Enter task: ")
            tasks.append({"title": title, "done": False})
            save_tasks(tasks)

        elif choice == "2":
            show_tasks(tasks)

        elif choice == "3":
            show_tasks(tasks)
            try:
                idx = int(input("Task number to mark done: ")) - 1
                if 0 <= idx < len(tasks):
                    tasks[idx]["done"] = True
                    save_tasks(tasks)
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":
            show_tasks(tasks)
            try:
                idx = int(input("Task number to delete: ")) - 1
                if 0 <= idx < len(tasks):
                    tasks.pop(idx)
                    save_tasks(tasks)
                else:
                    print("Invalid task number.")
            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":
            print("Goodbye! ✅")
            break

        else:
            print("Invalid choice! Please enter 1–5.")

if __name__ == "__main__":
    main()
