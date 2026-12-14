import random
import string

print("=" * 50)
print("       ADVANCED PASSWORD GENERATOR")
print("=" * 50)


def welcome_message():
    print("Welcome to Password Generator!")
    print("Create your own strong random password.")


def get_password_length():
    while True:
        try:
            length = int(input("\nEnter password length (minimum 8): "))

            if length < 8:
                print("Password must contain at least 8 characters.")

            elif length > 128:
                print("Maximum password length is 128.")

            else:
                return length

        except ValueError:
            print("Invalid input! Enter numbers only.")


def get_preferences():

    print("\nChoose character types:")

    uppercase = input("Include uppercase letters? (yes/no): ").lower()
    lowercase = input("Include lowercase letters? (yes/no): ").lower()
    numbers = input("Include numbers? (yes/no): ").lower()
    symbols = input("Include special symbols? (yes/no): ").lower()

    return uppercase, lowercase, numbers, symbols


def create_character_pool(preferences):

    uppercase, lowercase, numbers, symbols = preferences

    character_pool = ""
    required_characters = []

    if uppercase == "yes":
        character_pool += string.ascii_uppercase
        required_characters.append(random.choice(string.ascii_uppercase))

    if lowercase == "yes":
        character_pool += string.ascii_lowercase
        required_characters.append(random.choice(string.ascii_lowercase))

    if numbers == "yes":
        character_pool += string.digits
        required_characters.append(random.choice(string.digits))

    if symbols == "yes":
        special_symbols = "!@#$%^&*()-_+=?"
        character_pool += special_symbols
        required_characters.append(random.choice(special_symbols))

    return character_pool, required_characters


def generate_password(length, character_pool, required_characters):

    if not character_pool:
        return None

    if len(required_characters) > length:
        return None

    remaining_length = length - len(required_characters)

    password_characters = required_characters + [
        random.choice(character_pool)
        for _ in range(remaining_length)
    ]

    random.shuffle(password_characters)

    password = "".join(password_characters)

    return password


def check_password_strength(password):

    score = 0

    if any(char.isupper() for char in password):
        score += 1

    if any(char.islower() for char in password):
        score += 1

    if any(char.isdigit() for char in password):
        score += 1

    if any(not char.isalnum() for char in password):
        score += 1

    if len(password) >= 12:
        score += 1

    if score <= 2:
        return "Weak"

    elif score <= 4:
        return "Medium"

    else:
        return "Strong"


def display_password(password):

    print("\n" + "=" * 50)
    print("         GENERATED PASSWORD")
    print("=" * 50)

    print("Your Password:", password)
    print("Password Strength:", check_password_strength(password))

    print("=" * 50)


def main():

    welcome_message()

    while True:

        length = get_password_length()

        preferences = get_preferences()

        character_pool, required_characters = create_character_pool(preferences)

        if not character_pool:
            print("Error! Select at least one character type.")
            continue

        if len(required_characters) > length:
            print("Selected character types exceed password length.")
            continue

        password = generate_password(
            length,
            character_pool,
            required_characters
        )

        display_password(password)

        choice = input(
            "\nDo you want to generate another password? (yes/no): "
        ).strip().lower()

        if choice != "yes":
            print("\nThank you for using Password Generator!")
            print("Keep your passwords safe!")
            break


if __name__ == "__main__":
    main())