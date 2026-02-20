#Importing for data validation
import re
#Importing for SHA-256
import hashlib
#Importing for encrypt and decrypt
from cryptography.fernet import Fernet

#Create password strength function
def password_strength(password):
    score = 0

    #Check length of password
    if len(password) >= 16:
        score += 1

    #Uppercase check
    if re.search(r"[A-Z]", password):
        score += 1

    #Lowercase check
    if re.search(r"[a-b]", password):
        score += 1

    #Number check
    if re.search(r"\d", password):
        score += 1

    #Special character check
    if re.search(r"[!@#$%^&*(),.?:{}|<>]", password):
        score += 1

    #Determine score
    if score == 5:
        return "Very strong!"
    elif score >= 3:
        return "Moderately strong!"
    else:
        return "Weak."

#This function creates a one-way hash that cannot be reversed
def hash_password(password):
    sha256 = hashlib.sha256()
    sha256.update(password.encode())
    return sha256.hexdigest()

#This function encrypts a user's password
def encrypt_password(password, key):
    f = Fernet(key)
    return f.encrypt(password.encode())

#This function decrypts a user's password
def decrypt_password(encrypt_password, key):
    f = Fernet(key)
    return f.decrypt(encrypt_password).decode()


if __name__ == "__main__":

    print("---Password Strength Checker---")
    user_password = input("Enter a password: ")

    strength = password_strength(user_password)
    print("Password Strength:", strength)

    print("---Hashing Demo---")
    hashed = hash_password(user_password)
    print("SHA256 Hash:", hashed)

    print("---Encryption Demo---")
    key = Fernet.generate_key()

    encrypted = encrypt_password(user_password, key)
    print("Encrypted Password:", encrypted)

    decrypted = decrypt_password(encrypted, key)
    print("Decrypted Password:", decrypted)
