import random
import string

print("===================================")
print("      RANDOM PASSWORD GENERATOR")
print("===================================")

# Taking password length from the user
length = int(input("Enter the password length: "))

print("\nChoose the password type:")
print("1. Only Letters")
print("2. Letters and Numbers")
print("3. Letters, Numbers and Symbols")

choice = input("Enter your choice (1/2/3): ")

# Creating character set based on user choice
if choice == "1":
    characters = string.ascii_letters

elif choice == "2":
    characters = string.ascii_letters + string.digits

elif choice == "3":
    characters = string.ascii_letters + string.digits + string.punctuation

else:
    print("Invalid choice! Using all characters by default.")
    characters = string.ascii_letters + string.digits + string.punctuation

# Generating password
password = ""

for i in range(length):
    password += random.choice(characters)

print("\nGenerated Password:")
print(password)