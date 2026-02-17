shopping_list = { "Fruit" : ["Apple","Banana","orange"], "Vegetable" : ["potato","carrot","ginger"]}

while True:
    print("\n------ Shopping List Menu ------")
    print("1. Add Item")
    print("2. Remove Item")
    print("3. Show List")
    print("4. Exit")

    choice = input("Choose an option (1-4): ")

    if choice == "1":
        item = input("Enter item to add: ")
        shopping_list.append(item)
        print(item, "added to the list.")

    elif choice == "2":
        item = input("Enter item to remove: ")
        if item in shopping_list:
            shopping_list.remove(item)
            print(item, "removed from the list.")
        else:
            print("Item not found!")

    elif choice == "3":
        print("\nYour Shopping List:")
        if len(shopping_list) == 0:
            print("[List is empty]")
        else:
            for i in shopping_list:
                print("-", i)

    elif choice == "4":
        print("Exiting... Goodbye!")
        break

    else:
        print("Invalid option! Please try again.")
