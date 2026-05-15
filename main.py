password = input("Enter your password: ")

strength = 0

if len(password) >= 8:
    strength += 1

if any(char.isdigit() for char in password):
    strength += 1

if any(char.isupper() for char in password):
    strength += 1

special_chars = "!@#$%^&*()_+-=[]{}|;:,.<>?"
if any(char in special_chars for char in password):
    strength += 1

print("\nPassword Strength Result:")

if strength == 4:
    print("Strong password 💪")
elif strength == 3:
    print("Medium password ⚠️")
else:
    print("Weak password ❌")
