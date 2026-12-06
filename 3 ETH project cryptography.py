
from cryptography.fernet import Fernet
import os

KEY_FILE = "secret.key"

# 1. Generate Encryption Key
def generate_key():
    key = Fernet.generate_key()

    with open(KEY_FILE, "wb") as file:
        file.write(key)

    print("Encryption key generated successfully!")

# 2. Load Encryption Key
def load_key():
    if not os.path.exists(KEY_FILE):
        print("Key not found! Generate a key first.")
        return None

    with open(KEY_FILE, "rb") as file:
        return file.read()

# 3. Encrypt Message
def encrypt_message():
    key = load_key()
    if key is None:
        return

    message = input("Enter message: ")
    cipher = Fernet(key)

    encrypted = cipher.encrypt(message.encode())
    with open("encrypted_message.txt", "w") as file:
        file.write(encrypted.decode())
    print("\nEncrypted Message:")
    print(encrypted.decode())
    print("Saved as: encrypted_message.txt")

# 4. Decrypt Message
def decrypt_message():
    key = load_key()
    if key is None:
        return

    encrypted = input("Enter encrypted message: ")

    try:
        cipher = Fernet(key)
        decrypted = cipher.decrypt(encrypted.encode())
        with open("decrypted_message.txt", "w") as file:
                file.write(decrypted.decode())
        print("\nOriginal Message:")
        print(decrypted.decode())
        print("Saved as: decrypted_message.txt")

    except Exception:
        print("Invalid message or encryption key!")

# 5. Encrypt File
def encrypt_file():
    key = load_key()
    if key is None:
        return

    filename = input("Enter file name: ")

    try:
        with open(filename, "rb") as file:
            data = file.read()

        encrypted = Fernet(key).encrypt(data)

        with open(filename + ".encrypted", "wb") as file:
            file.write(encrypted)
        print(encrypted.decode())
        print("File encrypted successfully!")

    except FileNotFoundError:
        print("File not found!")

# 6. Decrypt File
def decrypt_file():
    key = load_key()
    if key is None:
        return

    filename = input("Enter encrypted file name: ")

    try:
        with open(filename, "rb") as file:
            data = file.read()

        decrypted = Fernet(key).decrypt(data)

        output_file = filename.replace(
            ".encrypted", "_decrypted.txt"
        )

        with open(output_file, "wb") as file:
            file.write(decrypted)

        print("File decrypted successfully!")
        print("Saved as:", output_file)
        print(decrypted.decode())

    except FileNotFoundError:
        print("File not found!")

    except Exception:
        print("Invalid key or corrupted encrypted file!")


def main():
    while True:
        print("""
================================
 CRYPTOGRAPHY SECURITY TOOLKIT
================================
1. Generate Encryption Key
2. Encrypt Message
3. Decrypt Message
4. Encrypt File
5. Decrypt File
6. Exit
""")

        choice = input("Enter your choice: ")

        if choice == "1":
            generate_key()

        elif choice == "2":
            encrypt_message()

        elif choice == "3":
            decrypt_message()

        elif choice == "4":
            encrypt_file()

        elif choice == "5":
            decrypt_file()

        elif choice == "6":
            print("Exiting Project...")
            break

        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
