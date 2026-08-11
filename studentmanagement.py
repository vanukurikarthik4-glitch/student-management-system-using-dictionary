# STUDENT MANAGEMENT SYSTEM USING DICTIONARY

students = {}

while True:
    print("\n***** STUDENT MANAGEMENT SYSTEM *****")
    print("1. Add Student")
    print("2. Display Students")
    print("3. Search Student")
    print("4. Update Marks")
    print("5. Delete Student")
    print("6. Find Topper")
    print("7. Find Average Marks")
    print("8. Count Students")
    print("9. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        roll = input("Enter Roll Number: ")
        name = input("Enter Student Name: ")
        marks = float(input("Enter Marks: "))

        students[roll] = {
            "Name": name,
            "Marks": marks
        }

        print("Student added successfully.")

    elif choice == 2:
        if students:
            print("\nStudent Records")
            for roll, details in students.items():
                print("---------------------------")
                print("Roll Number :", roll)
                print("Name        :", details["Name"])
                print("Marks       :", details["Marks"])
        else:
            print("No student records found.")

    elif choice == 3:
        roll = input("Enter Roll Number to search: ")

        if roll in students:
            print("Student Found")
            print("Name  :", students[roll]["Name"])
            print("Marks :", students[roll]["Marks"])
        else:
            print("Student not found.")

    elif choice == 4:
        roll = input("Enter Roll Number: ")

        if roll in students:
            new_marks = float(input("Enter New Marks: "))
            students[roll]["Marks"] = new_marks
            print("Marks updated successfully.")
        else:
            print("Student not found.")

    elif choice == 5:
        roll = input("Enter Roll Number to delete: ")

        if roll in students:
            del students[roll]
            print("Student deleted successfully.")
        else:
            print("Student not found.")

    elif choice == 6:
        if students:
            topper = max(students, key=lambda x: students[x]["Marks"])
            print("\nTopper Details")
            print("Roll Number :", topper)
            print("Name        :", students[topper]["Name"])
            print("Marks       :", students[topper]["Marks"])
        else:
            print("No student records found.")

    elif choice == 7:
        if students:
            total = 0
            for details in students.values():
                total += details["Marks"]

            average = total / len(students)
            print("Average Marks =", average)
        else:
            print("No student records found.")

    elif choice == 8:
        print("Total Students =", len(students))

    elif choice == 9:
        print("Thank You!")
        break

    else:
        print("Invalid choice. Please try again.")
