import random
import string

def generate_password(length, use_upper, use_digits, use_symbols):
    characters = string.ascii_lowercase

    if use_upper:
        characters += string.ascii_uppercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation

    if len(characters) == 0:
        return None

    return ''.join(random.choice(characters) for _ in range(length))

def main():
    print("=" * 40)
    print("        Password Generator")
    print("=" * 40)

    while True:
        try:
            length = int(input("\nEnter password length (8-64): "))
            if length < 8 or length > 64:
                print("Please enter a number between 8 and 64.")
                continue
        except ValueError:
            print("Invalid input. Enter a number.")
            continue

        use_upper = input("Include uppercase letters? (y/n): ").lower() == 'y'
        use_digits = input("Include numbers? (y/n): ").lower() == 'y'
        use_symbols = input("Include symbols? (y/n): ").lower() == 'y'

        try:
            count = int(input("How many passwords to generate? (1-10): "))
            if count < 1 or count > 10:
                print("Please enter a number between 1 and 10.")
                continue
        except ValueError:
            print("Invalid input. Enter a number.")
            continue

        print("\n--- Generated Passwords ---")
        for i in range(count):
            pwd = generate_password(length, use_upper, use_digits, use_symbols)
            print(f"{i+1}. {pwd}")

        again = input("\nGenerate more? (y/n): ").lower()
        if again != 'y':
            print("\nGoodbye! Stay secure 10" \
            "")
            break

if __name__ == "__main__":
    main()