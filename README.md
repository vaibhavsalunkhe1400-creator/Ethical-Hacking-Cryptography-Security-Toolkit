🔐 Cryptography Security Toolkit

📌 Project Overview
The Cryptography Security Toolkit is a Python-based command-line application designed to secure text messages and files using symmetric encryption.

This project uses the **Fernet encryption algorithm** from the Python Cryptography library to encrypt and decrypt sensitive data securely.

🎯 Objectives
- Understand symmetric-key cryptography.
- Generate and store encryption keys.
- Encrypt and decrypt text messages.
- Encrypt and decrypt files.
- Maintain data confidentiality and security.
- Practise Python programming and file handling.

 🛠️ Technologies Used
- Python
- Cryptography (Fernet)
- OS Module
- File Handling
- Exception Handling

 ✨ Features
1. Generate Encryption Key: Generates and saves a secure encryption key.
2. Encrypt Message: Encrypts user-entered text messages.
3. Decrypt Message: Decrypts encrypted messages using the secret key.
4. Encrypt File: Encrypts files and creates a separate encrypted copy.
5. Decrypt File: Recovers the original file using the correct encryption key.
6. Exit: Closes the application.

 📂 Project Structure


Cryptography-Security-Toolkit/
│
├── main.py
├── secret.key
├── encrypted_message.txt
├── decrypted_message.txt
├── README.md
└── requirements.txt
```

⚙️ Installation and Setup


```

Step 1: Install Required Library**

```bash
python -m pip install cryptography
```
```or
py -m pip install cryptography
```
Step 2 : Check Installation

```bash
python -c "from cryptography.fernet import Fernet; print('Installation Successful!')"
```

Step 3: Run the Application

```bash
python main.py
```

🔄 How It Works

1. Generate an encryption key.
2. Save the key in `secret.key`.
3. Enter a message or select a file.
4. Encrypt the data using Fernet.
5. Store the encrypted output.
6. Decrypt the data using the same secret key.

 🔒 Security Considerations
- Keep the encryption key private.
- Never share your secret key publicly.
- Store a secure backup of your encryption key.
- Without the correct key, encrypted data cannot be recovered.

 🚀 Future Enhancements
- Develop a graphical user interface (GUI).
- Add password-based key protection.
- Improve file selection options.
- Add activity logging.
- Implement automated testing.

👨‍💻 Developer
Vaibhav Rajendra Salunkhe

Cybersecurity | Ethical Hacking | Python Programming

 📜 Disclaimer
This project is developed for educational purposes to demonstrate cryptography, encryption, and decryption concepts. Use it only for data that you own or are authorized to protect.

---
⭐ If you find this project useful, consider giving it a star!
