import json
import os

FILE = "day_plan.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILE):
        with open(FILE, "r") as f:
            return json.load(f)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILE, "w") as f:
        json.dump(tasks, f, indent=4)

# Show tasks (READ ONLY - NO CHANGES)
def show_tasks(tasks):
    if not tasks:
        print("\nNo tasks for today 🌿")
        return

    print("\n====== TODAY'S PLAN ======")

    # sort by time for proper schedule feel
    tasks_sorted = sorted(tasks, key=lambda x: x["time"])

    for i, task in enumerate(tasks_sorted, start=1):
        status = "✓ Done" if task["done"] else "⏳ Pending"
        print(f"{i}. {task['time']} - {task['task']} | {status} | Priority: {task['priority']}")

# Add task
def add_task(tasks):
    task = input("Enter task: ")
    time = input("Enter time (e.g. 09:00 AM): ")
    priority = input("Priority (High/Medium/Low): ")

    tasks.append({
        "task": task,
        "time": time,
        "priority": priority,
        "done": False
    })

    save_tasks(tasks)
    print("Task added successfully ✔")

# Mark task as done
def mark_done(tasks):
    show_tasks(tasks)

    time = input("\nEnter TIME of task to mark as done: ")

    for task in tasks:
        if task["time"] == time:
            task["done"] = True
            save_tasks(tasks)
            print("Marked as completed 🎯")
            return

    print("Task not found!")

# Delete task (optional but useful)
def delete_task(tasks):
    show_tasks(tasks)

    time = input("\nEnter TIME of task to delete: ")

    for task in tasks:
        if task["time"] == time:
            tasks.remove(task)
            save_tasks(tasks)
            print("Task deleted 🗑")
            return

    print("Task not found!")

# Main menu
def main():
    tasks = load_tasks()

    while True:
        print("\n===== SMART DAY PLANNER =====")
        print("1. View Today's Schedule")
        print("2. Add Task")
        print("3. Mark Task Done")
        print("4. Delete Task")
        print("5. Exit")

        choice = input("Choose option: ")

        if choice == "1":
            show_tasks(tasks)

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            mark_done(tasks)

        elif choice == "4":
            delete_task(tasks)

        elif choice == "5":
            save_tasks(tasks)
            print("Day saved successfully 🌙")
            break

        else:
            print("Invalid option!")

if __name__ == "__main__":
    main()