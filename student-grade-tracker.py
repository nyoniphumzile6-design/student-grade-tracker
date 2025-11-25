# STUDENT GRADE TRACKER

students = {}

while True:
    print("\n=== STUDENT GRADE TRACKER ===")
    print("1. Add Student")
    print("2. View Students")
    print("3. Exit")

    choice = input("Choose option: ")

    if choice == "1":
        name = input("Enter student name: ")
        marks = float(input("Enter marks: "))
        students[name] = marks

    elif choice == "2":
        if not students:
            print("No students recorded yet.")
        else:
            for n, m in students.items():
                status = "Pass" if m >= 50 else "Fail"
                print(f"{n}: {m} ({status})")

    elif choice == "3":
        break

    else:
        print("Invalid choice.")
