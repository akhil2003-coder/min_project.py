students = {}

def add_student():
    name = input("Enter student name: ")
    marks = float(input("Enter marks: "))
    students[name] = marks
    print("Student added successfully!")

def display_students():
    if not students:
        print("No students found.")
        return

    print("\nStudent Records:")
    for name, marks in students.items():
        print(f"{name}: {marks}")

def show_average():
    if students:
        average = sum(students.values()) / len(students)
        print(f"Class average: {average:.2f}")
    else:
        print("No marks available.")

def show_topper():
    if students:
        topper = max(students, key=students.get)
        print(f"Topper: {topper} - {students[topper]} marks")
    else:
        print("No students found.")

while True:
    print("\n--- Student Marks Management ---")
    print("1. Add student")
    print("2. Display students")
    print("3. Show class average")
    print("4. Show topper")
    print("5. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_student()
    elif choice == "2":
        display_students()
    elif choice == "3":
        show_average()
    elif choice == "4":
        show_topper()
    elif choice == "5":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")
