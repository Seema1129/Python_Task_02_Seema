password = input("Enter Password: ")

has_upper = any(char.isupper() for char in password)
has_digit = any(char.isdigit() for char in password)

if len(password) >= 8 and has_upper and has_digit:
    print("Strong Password")
elif len(password) >= 6:
    print("Moderate Password")
else:
    print("Weak Password")