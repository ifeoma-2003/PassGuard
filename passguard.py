import getpass

def check_length(pw):
    if len(pw) >= 12:
        return 1
    else:
        return 0

def check_lowercase(pw):
    return any(char.islower() for char in pw)

def check_uppercase(pw):
    return any(char.isupper() for char in pw)

def check_digit(pw):
    return any(char.isdigit() for char in pw)

def check_symbol(pw):
    return any(not char.isalnum() and not char.isspace() for char in pw)

password =getpass.getpass("Enter a password: ")
password_length =len(password)
length_score = check_length(password)

print("Password length:", password_length)
if password_length >= 12:
    print("Length requirement met!")
else:
    print("Password is too short. Use at least 12 characters.")

has_lowercase = check_lowercase(password)
print("Contains lowercase letters:", has_lowercase)

has_uppercase = check_uppercase(password)
print("Contains uppercase letters:", has_uppercase)

has_number = check_digit(password)
print("Contains digit:", has_number)

has_special = check_symbol(password)
print("Contains special:", has_special)

score = 0

if length_score: 
    score += 1
if has_lowercase:
    score += 1
if has_uppercase:
    score += 1
if has_number:
    score += 1
if has_special:
    score += 1
print("Password strength score:", score, "/ 5")
if score <= 2:
    print("Password strength: Weak")
elif score <= 4:
    print("Password strength: Medium")
else:
    print("Password strength: Strong")
if password_length < 12:
    print("Recommendation: Use at least 12 characters.")
if not has_lowercase:
    print("Recommendation: Add lowercase letters (a-z).")
if not has_uppercase:
    print("Recommendation: Add uppercase letters (A-Z).")
if not has_number:
    print("Recommendation: Add numbers (0-9).")
if not has_special:
    print("Recommendation: Add special characters (!, @, #, $).")
                               