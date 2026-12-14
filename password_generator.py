
# ==================================================
#             ADVANCED PASSWORD GENERATOR
# ==================================================

import random
import string


# Function to display welcome message
def welcome_message():

    print("=" * 55)
    print("             PASSWORD GENERATOR")
    print("=" * 55)

    print("Welcome to the Advanced Password Generator!")
    print("Create strong and secure random passwords.")
    print("-" * 55)


# Function to get password length
def get_password_length():

    while True:

        try:

            length = int(input("\nEnter password length (minimum 8): "))

            if length < 8:
                print("Password length must be at least 8 characters.")

            elif length > 128:
                print("Maximum password length is 128 characters.")

            else:
                return length

        except ValueError:
            print("Invalid input! Please enter a whole number.")


# Function to get character preferences
def get_preferences():

    print("\nChoose the characters for your password:")

    uppercase = input("Include uppercase letters? (yes/no): ").lower()
    lowercase = input("Include lowercase letters? (yes/no): ").lower()
    numbers = input("Include numbers? (yes/no): ").lower()
    symbols = input("Include special symbols? (yes/no): ").lower()

    return uppercase, lowercase, numbers, symbols


# Function to create character pool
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


# Function to generate password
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


# Function to check password strength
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


# Function to display password
def display_password(password):

    print("\n" + "=" * 55)
    print("              GENERATED PASSWORD")
    print("=" * 55)

    print("Your Password:", password)

    print("Password Strength:", check_password_strength(password))

    print("=" * 55)


# Main program
def main():

    welcome_message()

    while True:

        length = get_password_length()

        preferences = get_preferences()

        character_pool, required_characters = create_character_pool(preferences)

        if not character_pool:

            print("\nError! Select at least one character type.")

            continue

        if len(required_characters) > length:

            print("\nSelected character types exceed password length.")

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


# Starting point of the program
if __name__ == "__main__":

    main()
