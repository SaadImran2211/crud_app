students = []

def generate_id():
    return len(students) + 1

def add_student(name, age, grade, department):
    student = {
        "ID": generate_id(),
        "Name": name,
        "Age": age,
        "Grade": grade,
        "Dept": department,
    }
    students.append(student)
    print(f"Student {name} added successfully!")

def view_student():
    if not students:
        print("No Student Found!")
        return
    print("\nStudent Records:")
    for student in students:
        print(f"ID: {student['ID']}, Name: {student['Name']}, Age: {student['Age']}, Grade: {student['Grade']}, Dept: {student['Dept']}")

def update_student(student_id, name, age, grade, department):
    if not students:
        print("No students available to update!")
        return
    for student in students:
        if student["ID"] == student_id:
            student["Name"] = name
            student["Age"] = age
            student["Grade"] = grade
            student["Dept"] = department
            print(f"Student ID {student_id} updated successfully!")
            return
    print("Student Not Found!")   # <-- only prints if no match found

def delete_student(student_id):
    global students
    if not students:
        print("No students available to delete!")
        return
    new_students = [student for student in students if student["ID"] != student_id]
    if len(new_students) == len(students):
        print("Student Not Found!")
    else:
        students = new_students
        print(f"Student ID {student_id} deleted successfully!")

def StudentMenu():
    while True:
        print("\n Student Management System")
        print("1. Add Student")
        print("2. View Student")
        print("3. Update Student")
        print("4. Delete Student")
        print("5. Exit")

        choice = input("Enter your Choice: ")
        if choice == "1":
            name = input("Enter Student Name: ")
            age = input("Enter Student Age: ")
            grade = input("Enter Student Grade: ")
            department = input("Enter Student Department: ")
            add_student(name, age, grade, department)

        elif choice == "2":
            view_student()

        elif choice == "3":
            if not students:
                print("No students available to update!")
            else:
                student_id = int(input("Enter Student ID to Update: "))
                name = input("Enter New Name: ")
                age = input("Enter New Age: ")
                grade = input("Enter New Grade: ")
                department = input("Enter New Department: ")
                update_student(student_id, name, age, grade, department)

        elif choice == "4":
            if not students:
                print("No students available to delete!")
            else:
                student_id = int(input("Enter Student ID to Delete: "))
                delete_student(student_id)

        elif choice == "5":
            print("Exiting... Thank you!")
            break
        else:
            print("Invalid choice, Please try again!")

StudentMenu()
