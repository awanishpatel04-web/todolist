tasks = []

while True:
    print("\n == TO DO List ==")
    print(" 1.view task")
    print("2.add task")
    print("3.delete task")
    print("4.exit")

    choice = input("Enter your choice (1-4):")


    if choice == "1":
        if len(tasks)== 0:
            print("no tasks in list")

        else :
            print("\nyour tasks:" )
            for i , task in enumerate(tasks, start=1):
                print(f"{i}.{task}")


    elif choice == "2":
        task = input("Enter the task: ")
        tasks.append(task)
        print("task added successfully!")



    elif choice == "3":
        if len(tasks) == 0:
            print("No tasks to remove.")

        
        else :
            print("\nyour tasks:" )
            for i , task in enumerate(tasks, start=1):
                print(f"{i}.{task}")
                
            try:
                    tasks_num = int(input("Enter the task number to remove:"))
                    if 1 <= tasks_num <= len(tasks):
                        removed_tasks = tasks.pop(tasks_num-1)
                        print(f"'{removed_tasks}' Removed successfully!")
                    
                    else:
                        print("! invalid task error")
            except ValueError:
                    print("please Enter the valid num:")

    elif choice == "4":
        print("thanks for using ToDo List app")
        break

    else: 
        print("invalid choice. Try again ")


                    

        
    


