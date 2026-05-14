# File Handling - Operations Part 2

file_name = "students.txt"

# =========================================
# 1. Read Existing File
# =========================================

print("----- Current File Content -----")

with open(file_name, "r") as file:
    content = file.read()
    print(content)

# =========================================
# 2. Append New Data
# =========================================

print("\n----- Add New Student -----")

name = input("Enter student name: ")
subject = input("Enter favorite subject: ")

with open(file_name, "a") as file:
    file.write(f"{name} likes {subject}.\n")

print("Data added successfully!")

# =========================================
# 3. Read Updated File
# =========================================

print("\n----- Updated File Content -----")

with open(file_name, "r") as file:
    updated_content = file.read()
    print(updated_content)

# =========================================
# 4. Count Lines, Words, Characters
# =========================================

with open(file_name, "r") as file:
    data = file.read()

    lines = data.splitlines()
    words = data.split()
    characters = len(data)

print("\n----- File Information -----")
print("Total Lines:", len(lines))
print("Total Words:", len(words))
print("Total Characters:", characters)

print("\nProgram completed successfully!")