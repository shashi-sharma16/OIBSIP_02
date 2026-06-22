import random 

print("=" * 40)
print("           PASSWORD GENERATOR")
print("=" * 40)

length = input("Enter Password Length:")
length = int(length)
characters = input("Include Letters? (yes/no): ").lower()
number = input("Include Numbers? (yes/no): ").lower()
symbol = input("Include symbols? (yes/no): ").lower()

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*"

result = ""

if characters == "yes":
    result += letters

if number == "yes":
    result += numbers

if symbol == "yes":
    result += symbols

if result == "":
    print("Please select at least one character type.")

password = ""

for i in range(length):
    password += random.choice(result)

print("=" * 40)
print("Your Generated Password is:", password)
print("=" * 40)