# Random Password Generator

import random
import string

# Function to generate password
def generate_password(length):

    # Combine all characters
    all_characters = (
        string.ascii_lowercase +
        string.ascii_uppercase +
        string.digits +
        string.punctuation
    )

    # Generate random password
    password = ""

    for i in range(length):
        password += random.choice(all_characters)

    return password


# Main Program
print("===== Random Password Generator =====")

length = int(input("Enter password length: "))

password = generate_password(length)

print("\nGenerated Password:")
print(password)