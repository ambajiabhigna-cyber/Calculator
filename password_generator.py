import string
import secrets


def generate_password(length):
    if length < 4:
        raise ValueError("Password length must be at least 4.")

    characters = (
        string.ascii_letters +
        string.digits +
        string.punctuation
    )

    password = ''.join(
        secrets.choice(characters)
        for _ in range(length)
    )

    return password


def check_strength(password):
    score = 0

    if len(password) >= 8:
        score += 1
    if any(c.islower() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c in string.punctuation for c in password):
        score += 1

    if score <= 2:
        return "Weak"
    elif score <= 4:
        return "Medium"
    else:
        return "Strong"


def main():
    print("================================")
    print("       PASSWORD GENERATOR")
    print("================================")

    try:
        length = int(input("Enter password length: "))

        password = generate_password(length)

        print("\nGenerated Password:", password)
        print("Password Strength:", check_strength(password))

    except ValueError as error:
        print("Error:", error)


if __name__ == "__main__":
    main()
    