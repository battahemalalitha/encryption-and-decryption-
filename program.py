

def encrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
            else:
                result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        else:
            result += char

    return result


def decrypt(text, shift):
    result = ""

    for char in text:
        if char.isalpha():
            if char.isupper():
                result += chr((ord(char) - ord('A') - shift) % 26 + ord('A'))
            else:
                result += chr((ord(char) - ord('a') - shift) % 26 + ord('a'))
        else:
            result += char

    return result


print("=" * 45)
print("   ENCRYPTION / DECRYPTION TOOL")
print("=" * 45)

while True:
    print("\n1. Encrypt Message")
    print("2. Decrypt Message")
    print("3. Exit")

    choice = input("\nEnter your choice (1/2/3): ")

    if choice == "1":
        message = input("Enter message: ")
        shift = int(input("Enter key (shift value): "))

        encrypted = encrypt(message, shift)

        print("\nEncrypted Message:")
        print(encrypted)

    elif choice == "2":
        message = input("Enter encrypted message: ")
        shift = int(input("Enter key (shift value): "))

        decrypted = decrypt(message, shift)

        print("\nDecrypted Message:")
        print(decrypted)

    elif choice == "3":
        print("\nThank you for using the tool!")
        break

    else:
        print("\nInvalid Choice! Please try again.")