password = "m4Rk2190o!e"
points = 0

if 8 <= len(password) <= 11:
    points += 1
elif len(password) >= 12:
    points += 2

has_lower = False
has_upper = False
has_digit = False
has_special = False

for char in password:
        if 'a' <= char <= 'z':
            has_lower = True
        elif 'A' <= char <= 'Z':
            has_upper = True
        elif '0' <= char <= '9':
            has_digit = True
        else:
            has_special = True

if has_lower:
    points += 1
if has_upper:
    points += 1
if has_digit:
    points += 1
if has_special:
    points += 1

common_passwords = ["admin", "123456", "password"]
for word in common_passwords:
    if word in password:
        points -= 2
        break

if points <= 0:
    print("Weak password")
elif 1 <= points <= 3:
    print("Medium password")
else:
    print("Strong password")