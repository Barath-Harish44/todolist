todo=[]
completed =[]
while True:
    print("To Do List")
    print("1. Add Task")
    print("2. View pending task")
    print("3. View completed task")
    print("4. Mark Task as completed")
    print("5. remove task")
    print("6. exit")
    print("\n")
    choice= input("Enter your choice : ")
    if choice=="1":
        task=input("Enter a New task : ")
        todo.append(task)
        print("task added")
        print("\n")
    elif choice=="2":
        if not todo:
            print("No pending task")
            print("\n")
        else:
            print("\nPending task : ")
            for i,t in enumerate(todo,1):
                print(f"{i}.{t}")
                print("\n")
    elif choice=="3":
        if not completed:
            print("No Completed task")
            print("\n")
        else:
            print("\ncompleted task : ")
            for i,t in enumerate(completed,1):
                print(f"{i}.{t}")
                print("\n")
    elif choice=="4":
        if not todo:
            print("No task to complete")
            print("\n")
        else:
            print("\npending task")
            for i,t in enumerate(todo,1):
                print(f"{i}.{t}")
            num=int(input("enter task number to mark completed"))
            if 1<=num<=len(todo):
                task_done=todo.pop(num-1)
                completed.append(task_done)
                print(f"marked as completed : {task_done}")
            else:
                print("Invalid task number")
    elif choice =="5":
        if not todo:
            print ("no task to remove")
        else:
            print("\nPending tasks :")
            for i,t in enumerate(todo,1):
                print(f"{i}.{t}")
            num=int(input("enter task number to remove"))
            if 1<=num<=len(todo):
                removed = todo.pop(num-1)
                print(f"removed : {removed}")
            else:
                print("Invalid task number")
    elif choice=="6":
            print("Exiting")
            break
    else:
            print("Invalid choice,try again") 
            # this is to do 1