def count_uppercase(password, index):
    if index == len(password):
        return 0
    if password[index] >= 'A' and password[index] <= 'Z':
        return 1 + count_uppercase(password, index + 1)
    else:
        return count_uppercase(password, index + 1)


def count_digits(password, index):
    if index == len(password):
        return 0
    if password[index] >= '0' and password[index] <= '9':
        return 1 + count_digits(password, index + 1)
    else:
        return count_digits(password, index + 1)


def count_special(password, index):
    if index == len(password):
        return 0
    if not (
        password[index] >= 'a' and password[index] <= 'z' or
        password[index] >= 'A' and password[index] <= 'Z' or
        password[index] >= '0' and password[index] <= '9'
    ):
        return 1 + count_special(password, index + 1)
    else:
        return count_special(password, index + 1)


password = input("Enter password: ")

uppercase = count_uppercase(password, 0)
digits = count_digits(password, 0)
special = count_special(password, 0)

print("Uppercase letters:", uppercase)
print("Digits:", digits)
print("Special characters:", special)
