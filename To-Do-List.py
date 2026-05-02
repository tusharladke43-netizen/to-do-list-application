class task:
    def _init_(self,description):
        self.description = description
        self.completed = False



    def mark_completed(self):
        self.completed = True



    def  __str__(self):
        status = "completed" if self.completed else "pending"
        return f"{self. description} = {status}"



class Todolist :
      def __init__(self):
          self.tasks = []



      def add_task(self,description) :
          task = self.tasks(description)
          self.tasks.append(task)
          print("Task added succesfully:")  



      def  view_task(self):
          if not self.tasks:
              print("not tasks available")

          else :
              print("\n yours tasks :")  
              for i ,task in enumerate(self.tasks,start = 1):
                  print("f{i}.{tasks}")


      def mark_tasks_completed(self,task_number):
          if 1 <= task_number <= len(self.tasks):
              self.tasks [task_number - 1 ].mark_completed()
              print("task marked as completed")         
          else:
              print("invaild task number!")    



def main():
    todo = Todolist()

    while True:
        print("\n--- TO-DO LIST MENU ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task as Completed")
        print("4. Exit")

        choice = input("Enter your choice: ")   # ✅ INSIDE loop

        if choice == "1":
            desc = input("Enter task description: ")
            todo.add_task(desc)

        elif choice == "2":
            todo.view_task()

        elif choice == "3":
            todo.view_task()
            try:
                num = int(input("Enter task number: "))
                todo.mark_tasks_completed(num)
            except ValueError:
                print("Please enter a valid number")

        elif choice == "4":
            print("Exiting... Goodbye!")
            break   # ✅ NOW inside loop → no error

        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()
     