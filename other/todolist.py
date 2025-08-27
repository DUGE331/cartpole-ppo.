def to_do_list():
    tasks = [] 

    while True:
        print("1.enter first task")
        print("2.remove a task")
        print("3.show all tasks")
        choice = input("type a number choice")

        if choice == "1": 
            task=input("enter task: ")
            tasks.append(task)
        elif choice == "2": 
            task=input("choose a task to remove: ")
            tasks.remove(task)
        elif choice == "3": 
            print(tasks)
to_do_list()

