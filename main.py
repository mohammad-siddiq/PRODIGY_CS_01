def caesar_encrypt(text, shift):
    """
    Encrypt text using Caesar Cipher with the given shift value
    """

    shift = shift % 26
    
    result = ""
    
    # Loop through every character in the input text
    for char in text:
        # Check if character is uppercase
        if char.isupper():
            # Encrypt uppercase characters
            result += chr((ord(char) + shift - 65) % 26 + 65)
        # Check if character is lowercase
        elif char.islower():
            # Encrypt lowercase characters
            result += chr((ord(char) + shift - 97) % 26 + 97)
        else:
            # Keep non-alphabetic characters as they are
            result += char
    
    return result

def caesar_decrypt(text, shift):
    """
    Decrypt text using Caesar Cipher with the given shift value
    """
    # Decryption is just encryption with negative shift
    return caesar_encrypt(text, -shift)

def main():
    print("=" * 50)
    print("CAESAR CIPHER PROGRAM")
    print("=" * 50)
    
    while True:
        print("\nWhat would you like to do?")
        print("1. Encrypt a message")
        print("2. Decrypt a message")
        print("3. Exit")
        
        choice = input("Enter your choice (1/2/3): ").strip()
        
        if choice == '3':
            print("Thank you for using the Caesar Cipher program. Goodbye!")
            break
        
        if choice not in ['1', '2']:
            print("Invalid choice! Please enter 1, 2, or 3.")
            continue
        
        # Get message from user
        message = input("\nEnter your message: ")
        
        # Get shift value from user with error handling
        try:
            shift = int(input("Enter shift value (1-25): "))
            
            # Validate shift value
            if shift < 1 or shift > 25:
                print("Shift value should be between 1 and 25. Using shift of 3 as default.")
                shift = 3
        except ValueError:
            print("Invalid input! Using default shift of 3.")
            shift = 3
        
        # Perform encryption or decryption
        if choice == '1':
            result = caesar_encrypt(message, shift)
            print(f"\nOriginal message: {message}")
            print(f"Encrypted message: {result}")
        else:  # choice == '2'
            result = caesar_decrypt(message, shift)
            print(f"\nEncrypted message: {message}")
            print(f"Decrypted message: {result}")
        
        # Show shift value used
        print(f"Shift value used: {shift}")
        
        # Ask if user wants to continue
        print("\n" + "-" * 50)
        another = input("Do you want to perform another operation? (y/n): ").strip().lower()
        if another != 'y':
            print("Thank you for using the Caesar Cipher program. Goodbye!")
            break

if __name__ == "__main__":
    main()