import random
import string

def generate_strong_password(length, use_uppercase, use_lowercase, use_digits, use_special):
    selected_sets = []
    all_characters = ""

    # Add selected character sets
    if use_uppercase:
        selected_sets.append(string.ascii_uppercase)
        all_characters += string.ascii_uppercase
    if use_lowercase:
        selected_sets.append(string.ascii_lowercase)
        all_characters += string.ascii_lowercase
    if use_digits:
        selected_sets.append(string.digits)
        all_characters += string.digits
    if use_special:
        selected_sets.append(string.punctuation)
        all_characters += string.punctuation

    if not selected_sets:
        return "Error: No character types selected!"
    
    if length < len(selected_sets):
        return f"Error: Length must be at least {len(selected_sets)} to include all selected types!"

    # Ensure at least one character from each chosen type
    password_chars = [random.choice(char_set) for char_set in selected_sets]

    # Fill the remaining length with random characters from all selected
    password_chars += [random.choice(all_characters) for _ in range(length - len(password_chars))]

    # Shuffle to avoid predictable patterns
    random.shuffle(password_chars)

    return ''.join(password_chars)

# Get user input
try:
    length = int(input("Enter desired password length: "))

    use_uppercase = input("Include uppercase letters? (y/n): ").lower() == 'y'
    use_lowercase = input("Include lowercase letters? (y/n): ").lower() == 'y'
    use_digits = input("Include numbers? (y/n): ").lower() == 'y'
    use_special = input("Include special characters? (y/n): ").lower() == 'y'

    # Generate and display password
    password = generate_strong_password(length, use_uppercase, use_lowercase, use_digits, use_special)
    print("\nGenerated Password:", password)

except ValueError:
    print("Invalid input! Please enter a number for length.")
