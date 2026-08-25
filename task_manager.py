def show_task(task_dict):
   print(f"Your tasks are {task_dict}")

def add_task(task_dict):
   task = input("What task would you like to add?: ").strip()
   if task == '':
       print("That is a blank task")
   elif task in task_dict:
       print("That task is already in your task list")
   else:
       task_dict[task] = "Pending"
       print(f"{task} added")

def remove_task(task_dict):
   task = input("What task would you like to remove?: ").strip()
   if task in task_dict:
       del task_dict[task]
       print(f"{task} removed")
   else:
       print(f"Oops! {task} is not in your task list")

def complete_task(task_dict):
   completed_task = input("Have you completed a task? (y/n): ").lower().strip()
   if completed_task == 'y':
       task = input("What task have you completed: ").strip()
       if task in task_dict:
           task_dict[task] = "Completed"
           print(task_dict)
       else:
           print(f"That {task} is not in your task list")
   elif completed_task == 'n':
       task = input("What task did you not completed: ").strip()
       if task in task_dict:
           task_dict[task] = "Incompleted"
           print(task_dict)
       else:
           print(f"That {task} is not in your task list")

task_dict = {}

is_running = True
while is_running:
   print("Welcome to the Task Manager")
   print("1. Show task")
   print("2. Add task")
   print("3. Remove task")
   print("4. Complete task")
   print("5. Exit")

   choice = input("Enter your choice (1:5): ").strip()

   if choice == '1':
       if task_dict == {}:
           print("You have no tasks")
       else:
           show_task(task_dict)
   elif choice == '2':
       add_task(task_dict)
   elif choice == '3':
       remove_task(task_dict)
   elif choice == '4':
       complete_task(task_dict)
   elif choice == '5':
       print("Thank you for using the Task Manager")
       is_running = False
   else:
       print("Invalid choice. Please enter a number between 1 and 5.")
