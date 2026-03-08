import random
import string

def generate_password(length, include_numbers, include_special):
    """
    Generates a random password based on the specified length and options.

    :param length: The length of the password
    :param include_numbers: Boolean to include digits
    :param include_special: Boolean to include special characters
    :return: The generated password as a string
    """
    chars = string.ascii_letters
    if include_numbers:
        chars += string.digits
    if include_special:
        chars += string.punctuation
    
    password = ''.join(random.choice(chars) for _ in range(length))
    return password

def main():
    """
    Main function to interact with the user and generate the password.
    """
    try:
        length = int(input("Enter password length: "))
        if length <= 0:
            print("Password length must be greater than 0.")
            return
        
        include_numbers = input("Include numbers? (y/n): ").lower() == 'y'
        include_special = input("Include special characters? (y/n): ").lower() == 'y'
        
        password = generate_password(length, include_numbers, include_special)
        print(f"Generated password: {password}")
    except ValueError:
        print("Invalid input. Please enter a valid number for length.")

if __name__ == "__main__":
    main()
