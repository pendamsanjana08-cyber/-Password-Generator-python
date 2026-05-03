from generator import generate_password
from utils import validate_length

try:
    length = int(input("Enter password length: "))

    use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
    use_digits = input("Include numbers? (y/n): ").lower() == 'y'
    use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

    valid, message = validate_length(length, use_upper, use_digits, use_symbols)

    if not valid:
        print("Error:", message)
    else:
        password = generate_password(length, use_upper, use_digits, use_symbols)
        print("Generated Password:", password)

except ValueError:
    print("Please enter a valid number.")