# Password Security Tool 

## **Overview**

The purpose of the Password Security Tool is to evaluate password strength, create a SHA-256 hash, and provide encryption and decryption. 


## **Features**

- Password strength evaluation
- SHA-256 hash
- Crypography  


## **Technologies Used**
- Language: Python 3.11.0
- Encryption: cryptography (Fernet)
- Hashing: hashlib (SHA256)
- Data Validation: re (regular expression) 


## **Installation**
- Download the project from GitHub 
  - git clone https://github.com/han-k-mitch/password_security.git
- Move into the project folder
  - cd password_security
- Install required dependencies
  - pip install -r requirements.txt

## **Usage**

- Run the program with:
  - main.py


## **Cybersecurity Concepts**

- Strong, unique passwords are the first line of defense, but are often overlooked. You can significantly reduce risk if you require employees to have strong passwords. I used guidance from DHS’s Cybersecurity and Infrastructure Security Agency (CISA) to determine strong passwords. 
- Hashing is a mathematical operation that produces a fixed-length bit stream and protects data integrity. 
- Encryption is a two-way cryptographic process that turns plaintext into a seemingly random stream of bits called ciphertext and protects data confidentiality.
- Encryption uses keys because even if the mathematical algorithm is public knowledge, that data remains secure because the key is unknown to the attacker. 


## **Output Example**

Password Strength: Very strong!

---Hashing Demo---

SHA256 Hash: 2513387df4c8c019f51f9d8589dbb972a55e804ecbdb59a68180feb2ffd084e0

---Encryption Demo---

Encrypted Password: b'gAAAAABpmLGxr-eI-8GuVdpCeLKDwmBSt1NBGZnz2lK6_dP8OqDUvNZ1cEif5akArO4j8s07vI0RRH3GVJ6kadlFaP_x8_Fs49V5wc4HyfzRZZuT4-jFJ68='

Decrypted Password: MyPassword1234567!


## **Future Improvements**

In the future, I would like to add salting, bcrypt, and logging. 


## **Disclaimer**

This project is for educational purposes only.

## **Author**
Hannah Karas Mitchell

## **References:**

Boyle, R. J., & Panko, R. R. (2021). Corporate computer security (5th ed.). Pearson. 

Cybersecurity and Infrastructure Security Agency. (n.d.). Require strong passwords. https://www.cisa.gov/audiences/small-and-medium-businesses/secure-your-business/require-strong-passwords.
