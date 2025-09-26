import string
import random

def get_password_length():
    while True:
        length = input("Enter desired password length (e.g., 8): ")
        if length.isdigit() and int(length) > 0:
            return int(length)
        else:
            print("Please enter a valid positive number.")

def get_character_sets():
    print("Choose character types to include in the password (enter Y or N):")
    use_letters = input("Include letters? (Y/N): ").strip().upper() == 'Y'
    use_digits = input("Include digits? (Y/N): ").strip().upper() == 'Y'
    use_symbols = input("Include symbols? (Y/N): ").strip().upper() == 'Y'
    
    if not (use_letters or use_digits or use_symbols):
        print("You must select at least one character type.")
        return get_character_sets()  # Recurse until valid
    
    character_pool = ""
    if use_letters:
        character_pool += string.ascii_letters
    if use_digits:
        character_pool += string.digits
    if use_symbols:
        character_pool += string.punctuation

    return character_pool

def generate_password(length, character_pool):
    password = ''.join(random.choice(character_pool) for _ in range(length))
    return password

def main():
    print("Welcome to the Random Password Generator!\n")
    length = get_password_length()
    character_pool = get_character_sets()
    password = generate_password(length, character_pool)
    print(f"\nGenerated password: {password}")

if __name__ == "__main__":
    main()
