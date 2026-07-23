import heapq
import datetime
import os



class Task:
    def __init__(self, description, due_date, priority, estimated_time):
        self.description = description
        self.due_date = due_date
        self.priority = int(priority)  
        self.estimated_time = estimated_time

    def __lt__(self, other):
        """Defines comparison based on priority."""
        return self.priority < other.priority

    def __str__(self):
        return (f"Task: {self.description}"
                f"Due Date: {self.due_date}"
                f"Priority: {self.priority}"
                f"Estimated Time: {self.estimated_time}")



class Scheduler:
    def __init__(self):
        self.tasks = []  

    def add_task(self, task):
        heapq.heappush(self.tasks, task)
        print("Task added successfully!")

    def get_next_task(self):
        if not self.tasks:
            print(" No tasks in the scheduler.")
            return None
        next_task = heapq.heappop(self.tasks)
        print("Next Task (Highest Priority):")
        print(next_task)
        return next_task

    def print_tasks(self):
        if not self.tasks:
            print("No tasks to display.")
            return
        print("--- All Scheduled Tasks (by Priority) ---")
        for task in sorted(self.tasks, key=lambda t: t.priority):
            print(task)
        print("-----------------------------------------")

    def save_to_file(self, filename="tasks.txt"):
        with open(filename, "w") as file:
            for task in sorted(self.tasks, key=lambda t: t.priority):
                file.write(f"{task.description},{task.due_date},{task.priority},{task.estimated_time}")
        print(f"Tasks saved successfully to '{filename}'")

    def read_from_file(self, filename="tasks.txt"):
        if not os.path.exists(filename):
            print(f"File '{filename}' does not exist.")
            return
        with open(filename, "r") as file:
            for line in file:
                description, due_date, priority, estimated_time = line.strip().split(",")
                task = Task(description, due_date, int(priority), estimated_time)
                heapq.heappush(self.tasks, task)
        print(f"Tasks loaded successfully from '{filename}'")



def main():
    scheduler = Scheduler()

    while True:
        print("========== TASK SCHEDULER ==========")
        print("1. Add a new task")
        print("2. View next task (highest priority)")
        print("3. Display all tasks")
        print("4. Save tasks to file")
        print("5. Load tasks from file")
        print("6. Exit")
        print("====================================")

        choice = input("Enter your choice (1-6): ")

        if choice == "1":
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            priority = input("Enter task priority (lower number = higher priority): ")
            estimated_time = input("Enter estimated time to complete: ")
            task = Task(description, due_date, priority, estimated_time)
            scheduler.add_task(task)

        elif choice == "2":
            scheduler.get_next_task()

        elif choice == "3":
            scheduler.print_tasks()

        elif choice == "4":
            scheduler.save_to_file()

        elif choice == "5":
            scheduler.read_from_file()

        elif choice == "6":
            print(" Exiting Task Scheduler. Goodbye!")
            break

        else:
            print(" Invalid choice. Please try again.")



if __name__ == "__main__":
    main()
