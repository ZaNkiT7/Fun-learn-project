# todo = []

# while True:
#     print("\n--- TO-DO-MENU---")
#     print("1. Add Task")
#     print("2. Veiw Tasks")
#     print("3. Remove Tasks")
#     print("4. Quit")
    
#     choice = input("Choose an option: ")
    
#     if choice == "1":
#         task = input("Enter your task: ")
#         todo.append(task)
#         print("Added!")
#     elif choice == "2":
#         print("\n Your Tasks:")
#         for i , t in enumerate(todo,1): # enumerate is maybe used to count or track
#             print(f"{i}.{t}")
#     elif choice == "3":
#         num = int(input("Enter a task to remove: "))
#         if 1 <= num <= len(todo):
        #   todo.pop(num-1)
#           print("Removed")
#         else:
#             print("Invalid number")
#     elif choice == "4":
#         break
#     else:
#         print("Invalid Choice")

todo = []

while True:
    print("\n--- TO-DO MENU ---")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Task")
    print("4. Quit")
    
    choice = input("Choose an option: ")
    
    if choice == "1":
        task = input("Enter your task: ")
        todo.append(task)
        print("Added!")
    
    elif choice == "2":
        print("\nYour Tasks:")
        for i, t in enumerate(todo, 1):  # enumerate gives index + value
            print(f"{i}. {t}")
    
    elif choice == "3":
        num = int(input("Enter task number to remove: "))
        if 1 <= num <= len(todo):
            todo.pop(num - 1)
            print("Removed!")
        else:
            print("Invalid number")
    
    elif choice == "4":
        break
    
    else:
        print("Invalid Choice")
