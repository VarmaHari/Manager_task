
from resource import list_tasks, get_task, create_task, update_task, delete_task


def print_table(tasks):
    if not tasks:
        print("\nNo tasks found.\n")
        return

    if isinstance(tasks, dict):
        tasks = [tasks]

    print(f"\n{'ID':<5}{'Title':<15}{'Description':<20}{'Priority':<10}{'Due Date':<15}{'Status':<10}")
    print("-" * 75)
    for task in tasks:
        print(f"{task.get('id',''):<5}{task.get('title',''):<15}{task.get('description',''):<20}{task.get('priority',''):<10}{task.get('due_date',''):<15}{task.get('status',''):<10}")
    print()


def main():
    print("Task Management System")
    print("1. List tasks")
    print("2. Get task")
    print("3. Create task")
    print("4. Update task")
    print("5. Delete task")
    print("6. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print_table(list_tasks(priority=None, status=None))


    elif choice == 2:
        task_id = int(input("Enter task ID: "))
        task = get_task(task_id)
        if task:
            print_table(task)
        else:
            print("\nTask not found.\n")

    elif choice == 3:
        title = input("Enter task title:")
        description = input("Enter task description:")
        priority = input("Enter task priority:")
        due_date = input("Enter task due date:")
        status = input("Enter task status:")
        create_task(title, description, priority, due_date, status)

    elif choice == 4:
        task_id = int(input("Enter task ID: "))
        title = input("Enter task title: ").strip()
        description = input("Enter task description: ").strip()
        priority = input("Enter task priority: ").strip()
        due_date = input("Enter task due date: ").strip()
        status = input("Enter task status: ").strip()
        update_task(task_id, title, description, priority, due_date, status)

    elif choice == 5:
        task_id = int(input("Enter task ID:"))
        delete_task(task_id)

    elif choice == 6:
        print("Exit")
        return

    else:
        print("Invalid choice")

    main()


if __name__ == "__main__":
    main()
