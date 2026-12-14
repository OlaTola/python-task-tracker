print("\n---Task Tracker---")

tasks = []

# Add a task
def add_task():
    user_input = input("Add a task title: ").strip()
    while not user_input:
        user_input = input("Title cannot be empty. Please add a task title: ").strip()

    task_id = max(task['id'] for task in tasks) + 1 if tasks else 1

    tasks.append({
        "id": task_id,
        "title": user_input,
        "status": "Pending"
    })
    print(f'''
Task added successfully:
    | Id: {task_id}
    | Title: {user_input}
    | Status: Pending
    ''')

# view all tasks
def view_tasks():

    if not tasks:
        print("\nNo task found!")

    else:
        print("\n---ALL TASKS---")
        print(f"{"Id":<5} | {"Title":<25} | {"Status":<12}")
        print("-" * 45)

        for task in tasks:
            print(f"{task['id']:<5} | {task['title']:<25} | {task['status']:<12}")

# Search task
def get_task_by_id(tasks, task_id):
    
    for task in tasks:
        if task['id'] == task_id:
            return task
    return None

# update task status
def update_status():
    try:

        user_id = int(input("Enter the task id: ").strip())
        task = get_task_by_id(tasks, user_id)
    except ValueError:
        print("Invalid task Id.")
        return

    if not task:
        print("No task with such id")
    
    else:
        task_id, title, status = task['id'], task['title'], task['status']

        print("\nTask Found")
        print(f'''
            Id: {task_id}
            Title: {title}
            Status: {status}
        ''')

        if status == 'Pending':
            action = input("Do you want to update this status as Completed? (y/n): ").strip().lower()
            while action not in ['y', 'n']:
                action = input("Invalid response, Please enter (y/n): ").strip().lower()

            if action == 'y':
                task['status'] = 'Completed'
                
        print(f'''
Task Details
    | Id: {task['id']}
    | Title: {task['title']}
    | Status: {task['status']}''')

def run_tracker():

    while True:
        print("Menu:")
        print("1. Add a task")
        print("2. View all tasks")
        print("3. Mark a task as complete")
        print("4. Exit")

        choice = input("\nEnter a menu option (1 - 4): ").strip()
        
        if choice not in ['1', '2', '3', '4']:
            print("Invalid option.")
            continue

        if choice == '1':
            add_task()

        elif choice == '2':
            view_tasks()

        elif choice == '3':
            update_status()

        elif choice == '4':
            print("Exiting Task Tracker...\n")
            break

run_tracker()