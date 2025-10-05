import os 

doc_path = os.path.expanduser("~/Documents")

if not os.path.exists(doc_path):
    os.makedirs(doc_path)

while True:
    print("\n===== STUDENT RECORD MANAGEMENT SYSTEM =====")
    print("1. Register Student")
    print("2. Open Student Record")
    print("3. Exit")
    choice = input("Enter your choice: ")

    if choice == "1":
        print("\n--- Register Student ---")
        student_no = input("Student No.: ")
        last_name = input("Last Name: ")
        first_name = input("First Name: ")
        middle_initial = input("Middle Initial: ")
        program = input("Program: ")
        age = input("Age: ")
        gender = input("Gender: ")
        birthday = input("Birthday (MM/DD/YYYY): ")
        contact_no = input("Contact No.: ")

        data = [
            f"Student No.: {student_no}",
            f"Full Name: {last_name}, {first_name} {middle_initial}.",
            f"Program: {program}",
            f"Age: {age}",
            f"Gender: {gender}",
            f"Birthday: {birthday}",
            f"Contact No.: {contact_no}"
        ]

        file_path = os.path.join(doc_path, f"{student_no}.txt")

        with open(file_path, "w") as f:
            for line in data:
                f.write(line + "\n")

        print(f"Student record for {student_no} saved in {file_path}")

    elif choice == "2":
        print("\n--- Open Student Record ---")
        student_no = input("Enter Student No.: ")
        file_path = os.path.join(doc_path, f"{student_no}.txt")

        try:
            with open(file_path, "r") as f:
                print(f"\n--- Student Record ({student_no}) ---")
                for line in f:
                    print(line.strip())
        except FileNotFoundError:
            print("Student record not found.")

    elif choice == "3":
        print("\n Congrats You Have Records Now. Goodbye:)!")
        break

    else:
        print("Invalid choice. Please try again.")