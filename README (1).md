# Cryptography and Blockchain Fundamentals

## Project Description
A menu-driven Python console application demonstrating SHA-256 hashing, RSA digital signatures, and a simple vehicle registration system.

## Objectives
- Generate a SHA-256 hash for a user-provided message.
- Generate a public-private key pair.
- Sign a message using the private key.
- Verify the signature using the public key.
- Register vehicle number plate, owner name, and model.
- Retrieve vehicle details by number plate.
- Reject duplicate number plates.

## Technologies Used
- Python 3
- hashlib
- cryptography library
- RSA public-private key cryptography
- SHA-256

## Menu Options
1. Generate SHA-256 Hash
2. Create and Verify Digital Signature
3. Register Vehicle
4. Get Vehicle Details
5. Exit

## Installation
Install Python 3, then run:

    pip install -r requirements.txt

## How to Run
From this project folder, run:

    python cryptography_blockchain.py

## How It Works
### SHA-256 Hashing
The user enters a message. The program generates and displays its SHA-256 hexadecimal hash.

### Digital Signature
The program generates an RSA public-private key pair when it starts. It signs the entered message using the private key and verifies the signature using the public key.

### Vehicle Registration
The user registers a vehicle with its number plate, owner name, and model. The number plate is used as a dictionary key, preventing duplicate registrations. Details can be retrieved by entering the number plate.

## Important Notes
- The RSA key pair is generated at program startup and is not saved. It changes when the program restarts.
- Vehicle records are stored in memory and are cleared when the program exits.
- This is an educational demonstration, not a production-ready vehicle database or signature service.

## Conclusion
This project demonstrates basic cryptographic operations and a simple vehicle registration system using Python.
