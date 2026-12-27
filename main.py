import json
import os
import random
DATA_FILE = "unimate_data.json"

# Load data from the file
def load_data():
   if os.path.exists(DATA_FILE):
       with open(DATA_FILE, "r", encoding="utf-8") as file:
           data = json.load(file)
       return data["tasks"], data["notes"]
   return [], []

# Save data to the file
def save_data(tasks, notes):
   data = {"tasks": tasks, "notes": notes}
   with open(DATA_FILE, "w", encoding="utf-8") as file:
       json.dump(data, file, ensure_ascii=False, indent=4)

# 1. Add a new task
def add_task(tasks):
   name = input("Enter task name: ").strip()
   if name == "":
       print("Task name cannot be empty.")
   else:
       tasks.append({"name": name, "completed": False})
       print("Task added successfully!")

# 2. View my tasks
def view_tasks(tasks):
   print("\n--- My Tasks ---")
   if len(tasks) == 0:
       print("No tasks available.")
       return
   completed = 0
   for i in range(len(tasks)):
       if tasks[i]["completed"]:
           status = "Completed"
           completed += 1
       else:
           status = "In Progress"
       print(f"{i + 1}. {tasks[i]['name']} - {status}")
   percentage = (completed / len(tasks)) * 100
   print("Progress:", round(percentage, 1), "%")

# 3. My study notes
def study_notes(notes):
   print("\n--- My Study Notes ---")
   if len(notes) == 0:
       print("No notes yet.")
   else:
       for i in range(len(notes)):
           print(f"{i + 1}. {notes[i]}")
   note = input("Write a new note (or press Enter to skip): ").strip()
   if note != "":
       notes.append(note)
       print("Note saved successfully!")

# 4. Complete a task
def complete_task(tasks):
   view_tasks(tasks)
   if len(tasks) == 0:
       return
   number = input("Enter task number: ")
   if number.isdigit() and 1 <= int(number) <= len(tasks):
       tasks[int(number) - 1]["completed"] = True
       messages = ["Great job!", "Well done!", "Keep going!"]
       print("Task completed!", random.choice(messages))
   else:
       print("Invalid task number.")

# Main program
def main():
   tasks, notes = load_data()
   choice = ""
   while choice != "5":
       print("\n===== UniMate =====")
       print("1. Add a New Task")
       print("2. View My Tasks")
       print("3. My Study Notes")
       print("4. Complete a Task")
       print("5. Save & Exit")
       choice = input("Enter your choice: ")
       if choice == "1":
           add_task(tasks)
       elif choice == "2":
           view_tasks(tasks)
       elif choice == "3":
           study_notes(notes)
       elif choice == "4":
           complete_task(tasks)
       elif choice == "5":
           save_data(tasks, notes)
           print("Your data has been saved!")
           print("Thank you for using UniMate!")
       else:
           print("Invalid choice. Try again.")
main()


