# File Handling Operations Part 1

file_name = "student.txt"

# ====================================
# 1. Read Complete File using read()
# ====================================

print("----- Using read() -----")

with open(file_name, "r") as file:
    content = file.read()
    print(content)

# ====================================
# 2. Read One Line using readline()
# ====================================

print("\n----- Using readline() -----")

with open(file_name, "r") as file:
    print(file.readline())
    print(file.readline())

# ====================================
# 3. Read All Lines using readlines()
# ====================================

print("\n----- Using readlines() -----")

with open(file_name, "r") as file:
    lines = file.readlines()
    print(lines)

# ====================================
# 4. Read File using loop
# ====================================

print("\n----- Using for loop -----")

with open(file_name, "r") as file:
    for line in file:
        print(line.strip())

print("\nProgram completed successfully!")