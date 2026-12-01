from StudentManager import StudentManager

manager = StudentManager()

while True:
    print("\nSTUDENT MANAGEMENT PROGRAM")
    print("************************** MENU **************************")
    print("**  1. Add student.                                     **")
    print("**  2. Update student information by ID.                **")
    print("**  3. Delete student by ID.                            **")
    print("**  4. Search students by name.                         **")
    print("**  5. Sort students by GPA.                            **")
    print("**  6. Sort students by major.                          **")
    print("**  7. Show student list.                               **")
    print("**  0. Exit                                             **")
    print("**********************************************************")

    try:
        key = int(input("Enter your choice: "))
    except ValueError:
        print("\nInvalid input! Please enter a number from the menu.")
        continue

    if key == 1:
        print("\n1. Add student.")
        manager.add_student()
        print("\nStudent added successfully!")

    elif key == 2:
        if manager.student_count() > 0:
            print("\n2. Update student information.")
            student_id = int(input("\nEnter ID: "))
            manager.update_student(student_id)
        else:
            print("\nStudent list is empty!")

    elif key == 3:
        if manager.student_count() > 0:
            print("\n3. Delete student.")
            student_id = int(input("\nEnter ID: "))
            if manager.delete_by_id(student_id):
                print("\nStudent with ID =", student_id, "has been deleted.")
            else:
                print("\nStudent with ID =", student_id, "does not exist.")
        else:
            print("\nStudent list is empty!")

    elif key == 4:
        if manager.student_count() > 0:
            print("\n4. Search students by name.")
            name = input("\nEnter a name to search: ")
            manager.show_students(manager.find_by_name(name))
        else:
            print("\nStudent list is empty!")

    elif key == 5:
        if manager.student_count() > 0:
            print("\n5. Sort students by GPA.")
            manager.sort_by_gpa()
            manager.show_students(manager.get_student_list())
        else:
            print("\nStudent list is empty!")

    elif key == 6:
        if manager.student_count() > 0:
            print("\n6. Sort students by major.")
            manager.sort_by_major()
            manager.show_students(manager.get_student_list())
        else:
            print("\nStudent list is empty!")

    elif key == 7:
        if manager.student_count() > 0:
            print("\n7. Show student list.")
            manager.show_students(manager.get_student_list())
        else:
            print("\nStudent list is empty!")

    elif key == 0:
        print("\nYou chose to exit the program!")
        break

    else:
        print("\nThis option does not exist!")
        print("\nPlease choose an option from the menu.")
