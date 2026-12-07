# Student Grades System
# 【entity-Ahmed Hamada¦canonical_name=Ahmed Hamada】 - Harbin Engineering University

# Student grades data
students = {
    "ahmed": 50,
    "ibrahim": 40,
    "ali": 30,
    "zyad": 85,
    "omar": 95,
    "sara": 70,
    "mona": 45,
    "karim": 20,
    "layla": 88,
    "adam": 60,
}

print("Welcome to Student Grades System!")
print("=================================")

while True:
    print("\nChoose what you want to do:")
    print("1 - Search for a student grade")
    print("2 - Show successful students (more than 40)")
    print("3 - Show failed students (40 or less)")
    print("4 - Show all students")
    print("5 - Add a new student")
    print("6 - Exit")

    choice = input("Enter your choice (1-6): ")

    # 1 - Search for a student grade
    if choice == "1":
        name = input("Enter student name: ").lower()
        if name in students:
            print(f"Grade of {name} is: {students[name]}")
        else:
            print("Student not found!")

    # 2 - Show successful students
    elif choice == "2":
        print("\n--- Successful Students (more than 40) ---")
        for name in students:
            if students[name] > 40:
                print(f"{name} : {students[name]}")

    # 3 - Show failed students
    elif choice == "3":
        print("\n--- Failed Students (40 or less) ---")
        for name in students:
            if students[name] <= 40:
                print(f"{name} : {students[name]}")

    # 4 - Show all students
    elif choice == "4":
        print("\n--- All Students ---")
        for name, grade in students.items():
            print(f"{name} : {grade}")
        print(f"Total students: {len(students)}")

    # 5 - Add a new student
    elif choice == "5":
        name = input("Enter new student name: ").lower()
        if name in students:
            print("This student already exists!")
        else:
            grade = int(input("Enter his grade: "))
            students[name] = grade
            print(f"{name} added successfully!")

    # 6 - Exit
    elif choice == "6":
        print("Goodbye! See you soon.")
        break

    else:
        print("Wrong choice! Please enter 1 to 6.")
