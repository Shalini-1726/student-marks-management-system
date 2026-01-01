# Student Marks Management and Analysis System

marks = []

while True:
    print("\n--- Student Marks Management System ---")
    print("1. Add a mark")
    print("2. Remove a mark")
    print("3. Show all marks")
    print("4. Show average marks")
    print("5. Show highest and lowest marks")
    print("6. Exit")

    choice = input("Enter your choice (1-6): ")

    # Add mark
    if choice == '1':
        mark = int(input("Enter mark to add: "))
        marks.append(mark)
        print("Mark added successfully.")

    # Remove mark
    elif choice == '2':
        mark = int(input("Enter mark to remove: "))
        if mark in marks:
            marks.remove(mark)
            print("Mark removed successfully.")
        else:
            print("Mark not found.")

    # Show all marks
    elif choice == '3':
        if marks:
            print("All marks:", marks)
        else:
            print("No marks available.")

    # Show average marks
    elif choice == '4':
        if marks:
            average = sum(marks) / len(marks)
            print("Average marks:", average)
        else:
            print("No marks to calculate average.")

    # Show highest and lowest marks
    elif choice == '5':
        if marks:
            print("Highest mark:", max(marks))
            print("Lowest mark:", min(marks))
        else:
            print("No marks available.")

    # Exit
    elif choice == '6':
        print("Exiting program.")
        break

    else:
        print("Invalid choice. Please try again.")