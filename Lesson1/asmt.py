# File Handling Project - Student Records

file_name = "students.txt"

while True:
    print("\n===== Student Record System =====")
    print("1. View Records (Read)")
    print("2. Add New Student (Append)")
    print("3. Overwrite File (Write)")
    print("4. Update First Line (r+ mode)")
    print("5. Exit")

    choice = input("Enter your choice: ")

    # 1. READ MODE
    if choice == "1":
        try:
            with open(file_name, "r") as file:
                print("\n--- Student Records ---")
                print(file.read())
        except FileNotFoundError:
            print("File does not exist yet!")

    # 2. APPEND MODE
    elif choice == "2":
        name = input("Enter student name: ")
        subject = input("Enter favorite subject: ")

        with open(file_name, "a") as file:
            file.write(f"{name} - {subject}\n")

        print("Student added successfully!")

    # 3. WRITE MODE (OVERWRITE)
    elif choice == "3":
        print("⚠ This will delete old data!")

        name = input("Enter student name: ")
        subject = input("Enter favorite subject: ")

        with open(file_name, "w") as file:
            file.write(f"{name} - {subject}\n")

        print("File overwritten successfully!")

    # 4. r+ MODE (READ + WRITE)
    elif choice == "4":
        try:
            with open(file_name, "r+") as file:
                content = file.readlines()

                if content:
                    print("Old First Record:", content[0].strip())

                    name = input("Enter new name: ")
                    subject = input("Enter new subject: ")

                    content[0] = f"{name} - {subject}\n"

                    file.seek(0)
                    file.writelines(content)

                    print("First record updated!")
                else:
                    print("File is empty!")

        except FileNotFoundError:
            print("File does not exist!")

    elif choice == "5":
        print("Exiting program...")
        break

    else:
        print("Invalid choice!")