def main():
  tasks = []
  while True:
      print("\n ==== To do list ====")
      print("1. add task")
      print("2. show tasks")
      print("3. mark as done")
      print("4. exit")

      choice = input("enter your choice number:")

      if choice == '1':
          print()
          n_tasks = int(input("how many tasks will you add:"))

          for i in range(n_tasks):
              task = input("enter the task:")
              tasks.append({"task": task, "done": False })
              print("task added")

      elif choice == '2':
          print("\nTasks:")
          for index, task in enumerate(tasks):
              status = "Done" if task["done"] else "Not done"
              print(f"{index + 1}. {task['task']} - {status}")

      elif choice == '3':
          task_index = int(input("enter which task to mark as done:")) - 1
          if 0 <= task_index < len(tasks):
              tasks[task_index]["done"] = True
              print("marked as done")
          else:
              print("invalid number")

      elif choice == '4':
          print ("exiting")
          break


      else:
          print("invalid input")

if __name__ == "__main__":
    main()
